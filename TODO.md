# TODO

Active high-value work only.  Completed and deferred historical checklists are
preserved in [`TODO-completed.md`](./TODO-completed.md).

## Entry Rules

- Every new TODO item or initiative must include an `Added YYYY-MM-DD` date.
- Keep only current, high-value work here; move completed or superseded items
  to `TODO-completed.md` during periodic cleanup.
- Research computation must answer a stated structural question.  Expanding a
  row range is not a goal by itself.
- Active mathematical sequencing may also be reflected in
  `docs/research/priorities.md`, but theorem status belongs in results, proof,
  and theory-index files.

## P0 — IA Loss-Ladder Closure

Added 2026-07-14; reframed 2026-07-18, 2026-08-01, 2026-08-02, and 2026-08-05.

Objective: obtain a row-uniform exclusion of nontrivial integer-cycle words by
proving higher-rung comparability and ground-rung exclusion on the exact
$4D$ quotient / $24D$ positive-loss ladder. Sheet no-new-level rigidity is
the next branch. Cap-flux and broader neutral-filter conjectures are stronger
secondary interfaces. The working loop is

```text
tractable exact data
  -> identify the obstruction mechanics
  -> formulate and prove the structural theorem
  -> extend it uniformly to all rows
  -> close integer admissibility.
```

The current coprime organizing object is the decoded rung sequence of
SDP-R18g--SDP-R18h: each rung has at most one rooted profile, and a neutral
child is exactly a contained lower rung. The full torsion-sheet ladder and
no-new-decoding gate govern the noncoprime extension. Theorem status
continues to come from results and proof files.

### Accepted 2026-08-05 OAC / GES promotion batch

- [x] Added 2026-08-05 — Promote OAC-R7b through OAC-R16 to carry-results
  and theory-result-index; add exposed-carry and binary-seam proof audits;
  advance directions pointer to epoch 03.
- [x] Added 2026-08-05 — Create GES workspace (GES-R1–R6); register GES
  symbols in both glossaries; add §1.2i block to theory-result-index.
- [x] Added 2026-08-05 — Record four 2026-08-04 OAC theory returns in work
  ledger and snapshots.
- [x] Added 2026-08-05 — Add state packet 10 (boundary OAC-R1–R16,
  GES-R1–R6) and ia-state-provenance-10.
- [x] Added 2026-08-05 — Scaffold manuscript-v5 directory with TODO, approval
  log, and editorial snapshots.
- [x] Added 2026-08-05 — Add probe_ges_dynamic and probe_oac_first_crossing_cores
  with smoke tests.
- [ ] Added 2026-08-05 — Resolve GES-C1 (ordered-pulse no-crossing) and
  GES-C2 (integral shadowing–flux completion); these are the lead GES debts.
- [ ] Added 2026-08-05 — Run probe_ges_dynamic on a nontrivial panel and
  promote any durable structural findings to the GES empirical-results file.
- [ ] Added 2026-08-05 — Run probe_oac_first_crossing_cores and record
  first-crossing corner / overshoot data in working_data/.

### Accepted 2026-08-02 loss-ladder reconciliation

- [x] Added 2026-08-02 — Preserve the accepted loss-ladder strategy snapshot
  and make Direction 06 the active epoch without rewriting Direction 05 or
  the append-only theory ledgers.
- [x] Added 2026-08-02 — Label State Packet 09 as the pre-ladder
  task-neutral handoff; retain it unchanged until a later explicit packet
  preparation.
- [ ] Added 2026-08-02 — Prove higher-rung comparability: every
  cycle-facing decoded rung $j\ge1$ contains a decoded lower-rung ideal,
  equivalently a legal upper filter of mass $24(j-i)D$.
- [ ] Added 2026-08-02 — Exclude the unique possible ground-rung decoding on
  every hypothetical positive-cycle row.
- [ ] Added 2026-08-02 — Split comparability into the one-bottom-gap no-wrap,
  level-one multi-bottom, and wrap/skip-multiple classes; prove that the
  split is exhaustive before treating boundary complexity as a theorem.
- [ ] Added 2026-08-02 — Prove the sheet no-new-level theorem: exclude a
  least-period cofactor decoding absent on the reduced row, or force a proper
  period or comparable lower sheet rung.
- [ ] Added 2026-08-02 — Extend the endpoint-zero sheet oscillation gate to
  arbitrary seam heights, control mixed seam--interior cancellation, and
  exclude the remaining ground-rung sheet decoding.
- [ ] Added 2026-08-02 — Use CTF-CF41, cap flux, principal-cone paths,
  resultants, prime-power gates, and local dynamics only where they discharge
  one of the rung or sheet debts above.

### Accepted 2026-08-01 SDP/filter reorientation — superseded as active queue

- [x] Added 2026-08-01 — Review and repair State Packet 09 for current-spine
  coverage and context completeness; incorporate SDP-R18c--SDP-R18e and
  CTF-R19b--CTF-R19c without changing the packet's major structure.
- [x] Added 2026-08-01 — Reconcile Direction 05, the debt pointer, research
  priorities, navigation, and this TODO around full-scale neutral filters;
  demote rank descent, proper-quotient rank, and closed rank-three work.
- [x] Added 2026-08-01; refined 2026-08-02 — Replace undifferentiated
  full-scale neutral-filter existence with higher-rung comparability plus
  ground-rung exclusion; retain the former statement as the umbrella
  equivalence.
- [x] Added 2026-08-01; demoted 2026-08-02 — Retain CTF-CF41 as a stronger
  secondary cap specialization, accounting separately for
  $\delta=f_1+d_-$ and the cap-invisibility of $f_1$.
- [x] Added 2026-08-01; refined 2026-08-02 — Require prime-power
  cancellation to return a comparable lower-rung legal filter modulo all of
  $D$; CTF-R19b remains the proper-quotient audit.
- [x] Added 2026-08-01; refined 2026-08-02 — Replace broad noncoprime
  transport with the full-sheet no-new-level, seam-height, and ground-sheet
  debts in the active Direction 06 queue.

### Accepted 2026-07-18 program reset — superseded as active queue

- [x] Added 2026-07-18 — Preserve the dated accepted reset, evidence boundary,
  demoted routes, and governance handoff in
  `resonant-extension/snapshots/ia-resonant-extension-program-reset-2026-07-18.md`.
- [x] Added 2026-07-18 — Rewrite canonical IA directions, the live debt
  matrix, and research priorities around the master-module audit,
  first-loss localization, higher-rank arithmetic, and bounded-complexity
  reduction.
- [x] Added 2026-07-18 — Prove the master operator/cokernel/carry/splitting,
  lifted-height, corrected finite-exponent relation-lattice/coprime quotient,
  and physical-to-gap Green compression package IA-F1--IA-F5; promote only
  audited statements as RE-R1--RE-R6, with the bridge gauge placed on the
  weighted lattice $\Lambda_L$.
- [x] Added 2026-07-18 — Durably reproduce the late-prefix closure-budget
  diagnostic on the corrected WU-E3 population; promote WU-R18's exact
  comparison and bound plus the finite WU-E3 extension after review.
- [x] Added 2026-07-18; demoted 2026-08-01 — Construct the six-part
  WU-R17/SP-R13 commuting
  diagram only if the general-bridge complexity reduction lands exactly in
  the SP population; otherwise derive the bounded Knight/mixed-radix circuit
  produced by that reduction.
- [x] Added 2026-07-18; demoted 2026-08-01 — Express WU-R18's exact
  suffix-numerator target
  $2^{n-B}R-3^{u-k}H=\rho(V)$ on WU-R17's finite parameter as one candidate
  engine for a bounded-circuit reduction, not as the governing architecture.
- [x] Added 2026-07-18; demoted 2026-08-01 — Prove the canonical R54 statement
   $D\nmid\operatorname{Res}(Q_J,X^u-2)$ for every legal two-Knight cap.
  Apply RBN-R4's modular factor-degree criterion first, then use RBN-R3's
  tame off-diagonal decomposition or wild-prime control only on the residual
  shared-factor families; do not return to uniform Mahler-size bounds.
- [x] Added 2026-07-18; superseded 2026-08-01 — State and prove the weakest
  exact theorem sending
  every admissible nonzero legal bridge to a bounded-rank cap or explicitly
  bounded Laurent circuit.
- [x] Added 2026-07-18 — Open the distinct prime-local coordination workspace
  and implement the streaming cap-by-prime-power dataset with cap summaries,
  switch witnesses, focused tests, and a detached pilot through the first
  switch rows.
- [x] Added 2026-07-18 — Reconstruct the full E1 $n\le60$ domain at
  prime-power resolution, decide the two single-resultant predicates, and
  build a switch micro-atlas only if the simpler statements fail.  PLC-E1
  verifies both single-resultant nondivisibility statements on all `738,963`
  caps, so one-resultant theory now precedes switch classification.
- [x] Added 2026-07-18 — Audit and correct the PLC-E1 local-depth relation.
  On all `2,064,674` records, both strict directions occur, so no ordering
  between $a_p$ and $b_p$ survives.  The canonical $R_2$ projection remains
  the first target only as the simplest sufficient one-resultant gate.
- [x] Added 2026-07-18 — Prove and promote WU-R19 global phasewise lift-zero
  and zero carry and WU-R20 reciprocal quarter-cylinder contact; preserve the
  superseded first-defect priority and current low-complexity/one-resultant
  snapshots.
- [x] Added 2026-07-18 — Open the contained reciprocal-band/local-norm theory
  round with one self-contained work ledger and one result file; audit and
  promote the all-root reciprocal band, sliding closure measure, tame
  distinguished-root norm decomposition, factor-degree killer, and corrected
  tame residue-field diagonal/off-diagonal decomposition as RBN-R1--RBN-R5.
- [x] Added 2026-07-18 — Classify the paired killer sets on the complete
  PLC-E1 domain.  Every one of the `738,963` caps has a common deficient prime
  power for $R_2$ and $R_3$; retain this as strong finite evidence for a
  symmetric paired theorem, not as a uniform result.
- [x] Added 2026-07-18; demoted 2026-08-01 — Define a cut-invariant repayment span, or an
  equivalent exact localization object, on the RBN-R1 band and prove the
  weakest isolation/cost dichotomy that sends nonzero legal bridges toward a
  bounded cap/circuit or a macroscopic RBN-R2/Green obstruction.
- [x] Added 2026-07-18; demoted 2026-08-01 — Derive Christoffel/Ostrowski concatenation for the
  WU-R14 forced reciprocal pair and $\chi_B$ as a candidate bounded-complexity,
  weight, or return theorem before any larger Hensel-tail census.
- [x] Added 2026-07-18 — Synchronize IA, wall-unification, resonant-extension,
  ABC, and repository navigation with the accepted framework while preserving
  append-only provenance and theorem status.
- [x] Added 2026-07-18 — Reconstruct and rerun the closure-budget and
  two-Knight-resultant probes with streaming artifacts and focused tests;
  promote WU-R18, the WU-E3 extension, and constrained-$\rho$ E1 at their
  exact scopes.
- [x] Added 2026-07-18 — Correct the toric-circuit proposal to a declared
  finite-exponent relation lattice or integral syzygy module, and defer any
  Hensel-skeleton probe until break, carry state, cost, normalization, row
  family, and asymptotic target are defined.

### Established foundation

- [x] Added 2026-07-14 — Preserve the immutable AB-isolation synthesis and
  claim-status register.
- [x] Added 2026-07-14 — Prove and index the mechanical trough identity,
  minimal-cycle primitive reduction, exact legal bridge bijection, isolation
  and support walls, laminar interval decomposition, rooted singleton minimum,
  scaling law, and band-depth law.
- [x] Added 2026-07-14 — Audit $M_{u,z}$, $m_A$, Layer 0 scope, root
  conventions, primitivity, residue/carry logic, and ABC/RLL interfaces.
- [x] Added 2026-07-14 — Correct the AB-mechanical narrow proof status: its
  final Layer 2 contradiction remains conditional on named debts.
- [x] Added 2026-07-15 — Prove and index zero-bridge cycle exclusion from
  Knight's theorem plus least-period primitivity; keep the independent ABC
  parent-anchor proof labeled conditional.
- [x] Added 2026-07-14 — Relocate constrained-$\rho$ families under
  `docs/research/integer-admissibility/` and repair navigation.

### Parallel word-floor exclusion program

- [x] Added 2026-07-16 — Seed the append-only exclusion work ledger with the
  evidence boundary, basin interface, easiest-to-hardest class register,
  per-class proof record, and first proof order.
- [x] Added 2026-07-16 — Create the IA word-floor exclusion thread,
  separating uniform fixed-row words, integer-supplied cohorts, and the
  adversarial high-floor tail.
- [x] Added 2026-07-16 — Review and promote the six-row supplied-window
  quantile table; record the empirical $n r_{0.50}$ and $n r_{0.90}$ bands
  without treating sample maxima as an envelope.
- [x] Added 2026-07-16 — Replace the explainer's fitted-as-observed supply-gap
  points with raw cohort median, $90$th-percentile, and maximum diagnostics.
- [x] Added 2026-07-16 — Complete and review the uniform fixed-row baseline at
  rows $n=65,149,233,317,401,485,1024$; promote its compact summary to `data/`
  and regenerate the empirical result entry.
- [x] Added 2026-07-16 — Create the empirical-result index and promote the
  exact $\rho/D$ anchors, sampled Poisson/collision final-row panels, and the
  row-$(10000,6309)$ high-epoch gcd convergence trace used by the explainer;
  make the figure generator read only those pinned canonical tables.
- [x] Added 2026-07-16 — Complete and review the detached uniform fixed-row
  log-floor panel at $n=10^4,10^5,10^6$; promote its compact summary and add
  its result to the empirical index while retaining raw word-level records in
  `working_data/average_word_floor/`.
- [x] Added 2026-07-16 — Implement and exhaustively cross-check a fixed-width
  integer-word $\rho$ engine with balanced exact, modular, and log-coordinate
  paths plus a cyclic log-floor recurrence suitable for million-bit rows.
- [x] Added 2026-07-16 — Formally derive from R35–R36 the dyadic bridge-mass
  ceiling
  $m(L)/m_A < 4\Lambda_{n,u}Q_2(L)/S_u(\Lambda_{n,u})$, audit root
  conventions, and promote it only after proof review.
- [x] Added 2026-07-16 — Promote the clumped one-block endpoint to the first
  exclusion-class statement and tabulate its exact basin predicate on the
  positive-$D$ row catalog; then derive the two-block boundary-minimum formula
  without assuming rooted monotonicity survives cyclic root competition.
- [x] Added 2026-07-16 — Extract a complete two-block basin ceiling from the
  exact boundary formula, proving a uniform $C/n$ relative-floor bound by the
  two boundary multipliers and their product $\Lambda_{n,u}$.
- [x] Added 2026-07-16 — Generalize the two-block geometric-mean proof to a
  cyclic partial-product ceiling for every fixed number $k$ of one-runs, with
  explicit dependence on $k$ and $\Lambda_{n,u}$.
- [x] Added 2026-07-17 — Promote the two-Knight-interval Mahler screen, combine
  it with the bulk $C/n$ panels, W7's exact fixed-row minimum, and ER1's
  random-residue null model, and close floor loss and raw residue statistics
  as standalone terminal IA routes.
- [x] Added 2026-07-17 — Mark the remaining large-sample, $Q_2$, tail,
  growing-block, and localization tasks deferred rather than active; reopen
  them only when a new arithmetic or return-loss interface can use them.

### Documentation cleanup

- [x] Added 2026-07-18 — Complete the second-pass repair of the undated IA
  state-prompt template: separate first-loss and selector phase coordinates,
  install only the corrected transport interface, add population provenance
  and full HSE limitations, synchronize WU-R15--WU-R17/WU-E4, and pass the
  adversarial handoff audit in
  `docs/research/integer-admissibility/prompts/todo-prompt-repair.md`.
- [x] Added 2026-07-18 — Extract the frozen selector-phase theorem library
  into first-class canonical results files, assign SP-R1--SP-R37 and SP-N1,
  preserve exact finite/conditional scopes, reconcile the whole-prefix
  homogeneous multiplier with reserved $A_i$, and ripple active imports and
  navigation away from historical L-label-only citations.
- [ ] Added 2026-07-17 — Finish the current-doc notation cleanup for proof and
  proof-sequence derivatives after the first-class results files: normalize the
  determinant parent to $U_{\mathrm{par}}/V_{\mathrm{par}}$ and keep selector
  entrance / interval symbols aligned with $Y_b$, $\mathcal A_p$, and
  $\mathcal M_p$ across the remaining non-archived IA proof stack.

### Algebraic obstruction program

- [x] Added 2026-07-15 — Split the cycle-facing wall into rank-zero closure,
  universal first-defect pinning, a prefix–bulk–suffix wall,
  mechanical-residue obstruction, and the total rooted-plus-rotation basin
  wall.
- [x] Added 2026-07-15; superseded 2026-07-18 — Replace the broad request to
  combine rooted loss, root competition, primitivity, laminar structure,
  residue compatibility, closure, and carry/contact structure with the exact
  meeting theorem and declared rank-two families above.
- [x] Added 2026-07-14 — Prove that every legal singleton bridge is primitive.
- [x] Added 2026-07-14 — Classify the canonical maximum-plateau tie-break for
  singleton bridges, the remaining refinement of the rooted rank-one theorem.
- [x] Added 2026-07-14; closed 2026-07-18 — The stronger claim that the least
  positive canonical bridge is always singleton is not needed after complete
  singleton exclusion; retain the finite C2 observation at its stated scope.
- [x] Added 2026-07-14 — Derive exact one-interval and two-token
  syndromes, including their legal nesting/disjointness and residue formulas.
- [x] Added 2026-07-15 — Prove R16–R17: universal first-defect valuation,
  exact arithmetic-band pinning, $p=1$ exclusion, and the equivalent
  first-loss-cylinder congruence for every nonzero legal bridge.
- [x] Added 2026-07-15; absorbed 2026-07-18 — Retain the universal
  power-of-two factor inside the declared rank-two arithmetic-fiber task;
  singleton treatment is complete.
- [x] Added 2026-07-15; deferred 2026-07-18 — Do not analyze the pinned band
  representative over broad continued-fraction or determinant rays until a
  current localized family requires that uniformity.
- [x] Added 2026-07-15; superseded 2026-07-18 — Do not develop the F8
  prefix–bulk–suffix wall for arbitrary $\alpha<1/3$ independently of the
  WU-R17/partial-closure meeting theorem.
- [x] Added 2026-07-15 — Replace the proposed affine-prefix upper bound with
  R18–R19: the exact pinned prefix-completion residual, forced first-defect
  phase, and prefix-support reduction.
- [x] Added 2026-07-15 — Prove R20–R22: the dual ternary-cylinder address,
  backward block recurrence, cap-forced zero-carry interval, and exact
  cross-radix pin under modulus domination.
- [x] Added 2026-07-15 — Prove and index R24–R26: mixed-radix cylinder-pair
  composition, no-lift factorization, and cross-determinant prefix completion.
- [x] Added 2026-07-15 — Defer proposed R27 without promotion after R30–R31;
  reopen iterated cap descent only if a distinct factor theorem avoids the
  neighboring standard-pair incompatibility.
- [x] Added 2026-07-15 — Prove and index R28–R29: the corrected ordered
  Christoffel cross-determinant recurrence and favorable-node no-lift
  exclusion.
- [x] Added 2026-07-15 — Prove R30: on the neighboring standard-pair grammar,
  $v_3(\Omega)=u(U_{\mathrm L})-1$, so R29 valuation domination is incompatible
  with the required odd-count orientation.
- [x] Added 2026-07-15 — Prove and index R31: the standard-orientation
  $b=0$ mismatch is one ternary digit, in a parity-fixed two-element signed
  class; record explicitly that it supplies neither a sign nor exclusion.
- [x] Added 2026-07-15; deferred 2026-07-18 — Reopen the R31-to-parent-anchor
  or Green map only after a proved connector places a current residual family
  in its exact factor, phase, and coverage hypotheses.
- [x] Added 2026-07-15 — Prove and index R32's cycle-facing weighted-support
  budget and R33's standard-pair residual divisibility/sign corollary.
- [x] Added 2026-07-15; absorbed 2026-07-18 — The quarter-cap/contact
  interface is now part of the six-part WU-R17 connector on a declared
  bounded-rank family; singleton treatment is complete.
- [x] Added 2026-07-15; absorbed 2026-07-18 — The requested common scalar
  identity is now the exact meeting-theorem task above, with WU-R17's finite
  parameter and the partial-closure corridor as the first interface.
- [x] Added 2026-07-15 — Prove and index R34, the exact complete cyclic
  response of every legal singleton $L=e_p$, including its adjacent-dipole
  transport and affine contrast recurrence.
- [x] Added 2026-07-16 — Prove and index R35–R36: exact diagonal bridge gauge,
  level-set Green superposition, Green-column partition, uniform singleton
  half-floor bound, and near-critical $O(1/u)$ relative loss.
- [x] Added 2026-07-16 — Audit Knight's original proof and prove R37, the exact
  one-defect reverse-root residual; record that Knight supplies a sparse
  three-monomial congruence rather than a positive stability margin.
- [x] Added 2026-07-16 — Prove and index R38: the Bézout monomial generator,
  exact reversal law $\delta_q=\delta+1-n$, legal-remainder bijection, and
  normalized Knight polynomial
  $\gamma^{\delta+1}-\gamma+1\equiv0\pmod D$.
- [x] Added 2026-07-16 — Prove and index R39's complementary short-side
  polynomial and opposite-edge radical filter.
- [x] Added 2026-07-16 — Prove and index R40, the complete infinite exclusion
  of the coprime $\delta=1$ singleton family; record it as the first complete
  remainder family closed by the Knight-polynomial mechanism, distinct from
  R17's earlier $p=1$ exclusion.
- [x] Added 2026-07-16 — Close R34 maximizing-phase classification as a cycle-
  closure task after R45; retain it only as optional Green structure.
- [x] Added 2026-07-16 — Supersede the R40 fixed-boundary singleton extension
  as a closure task after R44 proves complete coprime singleton exclusion.
- [x] Added 2026-07-16 — Supersede the quotient-Knight singleton residual as a
  closure task after R42 excludes every noncoprime singleton row.
- [x] Added 2026-07-16 — Defer adaptive Layer 2 cylinder classification of
  singleton Knight remainders; it is no longer required after R45.
- [x] Added 2026-07-15 — Close singleton maximizing-phase contact
  classification as an active task; exact arithmetic already excludes the
  family.
- [x] Added 2026-07-16; absorbed 2026-07-18 — Use R35's exact Green
  superposition for one interval and two laminar tokens only inside the
  declared rank-two arithmetic and meeting tasks; no Green interaction term
  remains to prove.
- [x] Added 2026-07-15; deferred 2026-07-18 — Reopen an intercept-aware
  recurrence for $(R,H,\Xi,K_B)$ only if the WU-R17 connector selects those
  residual quarter factors.
- [x] Added 2026-07-15; deferred 2026-07-18 — Extract a quarter-cap modulus
  onset only after a current theorem requires it; keep it distinct from any
  Baker onset.
- [x] Added 2026-07-15; deferred 2026-07-18 — Reopen the cycle-facing
  suffix-gap implication only for a WU-localized residual family.
- [x] Added 2026-07-15; deferred 2026-07-18 — Test representability of a
  pinned residual $K_B$ only after an exact connector produces a suffix-gap
  survivor.
- [x] Added 2026-07-15 — Audit the proved asymptotic low-entry theorem and
  prove F8: aligned low entry at the canonical bridge root, with a zero-address
  tail and suffix-singleton pinning whenever $3B+C<n$.
- [x] Added 2026-07-15; deferred 2026-07-18 — Extract a numerical
  Baker/irrationality onset only after a current uniform obstruction selects
  the cap fraction and needs that onset.
- [x] Added 2026-07-15 — Send a self-contained manual-chat theory-agent
  handoff containing the current proved algebra, neutral width-and-band data,
  IA-G4/IA-S5 debts, and current directions/debt matrix for algebraic work and
  an independent program review.

### Directed finite computation

- [x] Added 2026-07-15; closed 2026-07-18 — Do not build the R34 singleton
  dangerous-phase atlas as a closure task; R45 already excludes the family.

- [x] Added 2026-07-14 — Implement and test compressed Christoffel evaluation
  of $M_{u,z}$, modular $M_{u,z}$, and the exact eligible singleton minimum.
- [x] Added 2026-07-14 — Implement a streaming detached width-and-band probe
  and validate it against the $n\le18$ exact census.
- [x] Added 2026-07-14 — Complete the exact panels through $n\le256$ and the
  declared six-row performance panel through $n=1{,}569{,}221$.
- [x] Added 2026-07-14 — Implement compressed arbitrary interval-token sums
  when required by the one-interval/two-token algebra.
- [x] Added 2026-07-15 — Implement and run the exact streaming contact-cut
  census through $n\le256$ and at the aligned quarter-cap on the declared six
  large rows; record only exact test-stage outcomes.
- [x] Added 2026-07-15 — Extend the contact diagnostic with the R20–R22 dual
  address, zero-run, modulus-domination, cross-radix, evidence-class, and exact
  gap-predicate fields; run the declared audit panels.
- [x] Added 2026-07-15 — Audit the proposed direct backward $3$-adic evaluator;
  prove its R23 precision law and quantify the required quarter-cap state on
  the positive-denominator row catalog.
- [x] Added 2026-07-15 — Implement and test the exact cylinder-pair monoid and
  validate R24–R25 on all binary words through length $10$ and first aligned
  splits at caps $1/4,1/6,1/8,1/10$ on the tractable catalog panel.
- [x] Added 2026-07-15 — Explore an alternate compressed witness through
  R28–R31; the neighboring standard-pair representation gives no universal
  favorable node and leaves a two-sign boundary residual.
- [x] Added 2026-07-15 — Do not extend the cylinder-pair implementation to
  recursive neighboring no-lift depth after R30; any intercept-aware extension
  requires a separately proved factor theorem.
- [x] Added 2026-07-15 — Run one bounded metadata-only ordered-Christoffel
  coverage audit on forced cap segments, recording node dimensions,
  $(v_2(\Omega),v_3(\Omega))$, first favorable depth, directive prefixes, and
  the prior $b=0$ cases; close the neighboring-pair excursion after its exact
  zero-coverage classification.
- [x] Added 2026-07-15 — Close the neighboring-pair ray-recurrence search after
  R30–R31; do not launch another modular search without a structured
  obstruction interface and exact predicate.
- [x] Added 2026-07-15 — Run one bounded streaming round for the exact R32
  support budget, lower/upper quarter-contact scalar classifier, and R33
  divisibility/size alternatives; report one compact factual summary.
- [x] Added 2026-07-15; deferred 2026-07-18 — Do not launch the generic
  pinned-representative or mechanical-suffix panel until a current theorem
  specifies the recurrence, family, exact fields, and obstruction predicate.
- [ ] Added 2026-07-15 — If an eventual uniform theorem begins above
  $u=1.375\times10^{11}$, specify and run a streaming finite certificate only
  for the intervening theorem-defined domain, then return that certificate
  packet for theory review.

The intended closure architecture is a uniform algebraic exclusion or a
uniform obstruction forcing some coordinate below a symbolic finite basin
cutoff $X$.  The current Barina and Hercher bounds provide the strongest
available numerical instantiation but should not determine the response
theorem.  A new finite certificate is conditional on a theorem whose onset
lies above the imported cycle domain, not a default stage.
Do not target a genuine Layer 0 survivor row without a specific unresolved
mechanism that cannot be decided by this architecture.  Survivor-scale
computation requires an explicit written justification before it is added
here.

### IA program reorientation

- [x] Added 2026-07-14 — Reconcile the canonical merged AB proof's debt table
  with later Layer 2 result claims; do not cite AB exclusion until the conflict
  is resolved.
- [x] Added 2026-07-15 — Incorporate the first post-isolation theory-agent
  review without treating its theorem-ladder refinements as a program reset.
- [x] Added 2026-07-14 — Publish an interim canonical IA rewrite around
  structural amplification, sparse residue/carry cells, and replaceable ABC,
  selector, and RLL modules.
- [x] Added 2026-07-14 — Leave one canonical current directions file and one
  compact current debt matrix.
- [x] Added 2026-07-15 — Replace the interim singleton-first directions with
  the user-accepted 2026-07-18 resonant-extension localization/arithmetic
  framework; preserve the earlier synthesis as dated provenance.
- [x] Added 2026-07-27 — Reconcile the post-Packet-06 IA program in
  Directions 05 around legal-positive transverse closure: primitive
  first-return exclusion is the lead coprime target, interval transfer and
  peel-debt control are companion mechanisms, and lifted-cylinder cycle
  rigidity remains the exact noncoprime branch.
- [x] Added 2026-07-27; superseded 2026-08-01 — Prepare the self-contained IA-05/D2 theory packet
  for arbitrary-rank same-bridge first-return acyclicity; include CTF-N1,
  CTF-E2--CTF-E4 boundaries, and the RT-R10 interval hull, and require an
  exact ranking, proof, or minimal obstruction before authorizing another
  probe.
- [x] Added 2026-08-02 — Reconcile Direction 06 around the exact loss
  ladder: make higher-rung comparability and ground-rung exclusion the P0
  pair, place sheet no-new-level rigidity next, demote the cap conjectures,
  and preserve Packet 09 as the pre-ladder handoff.
- [x] Added 2026-08-03 — Audit and preserve the all-row order-Apéry/carry
  synthesis, promote its valid common results and repaired first-crossing
  lemma in a new workspace, and open Direction 07 around extremal rigidity
  plus monotone carry completion while retaining SDP/SDN as theorem sources.

## P1 — Research Document Integrity

Added 2026-07-13; retained 2026-07-14.

- [x] Added 2026-07-15 — Refactor `theory-result-index.md` into an externally
  readable, comprehensive theorem-level catalog of every distinct canonical
  named proved result: precise standalone statements in current notation,
  supporting-chain name/status/source coverage, explicit hypotheses and proof
  status, and a compact local glossary, with directions, open targets,
  empirical panels, and program status removed.
- [x] Added 2026-07-13 — Establish the IA explainer and
  `docs/research/symbol-glossary.md` as the first clean terminology/symbol
  baseline.
- [x] Added 2026-07-16 — Add `empirical-result-index.md` with evidence classes,
  provenance requirements, uncertainty boundaries, and initial canonical
  entries for the $\rho\bmod D$ null model and supplied-floor quantiles.
- [ ] Added 2026-07-16 — Audit existing factual multi-run summaries for
  empirical-index promotion, beginning with exact constrained-$\rho$ censuses,
  width/band panels, contact-cut panels, and finite RLL audits; do not index
  exploratory or strategy-selecting computation as a result.
- [ ] Added 2026-07-14 — Audit every new AB-isolation symbol and term before
  promoting it beyond constrained-$\rho$; propagate settled replacements
  through current results, directions, the theory index, and later explainers.
- [ ] Added 2026-07-13 — Complete the terminology/source audit table for
  AB-supported rows, rooted words and necklaces, branch/parity words, cyclic
  profiles, cylinder residues, transport language, and proof-status labels.
- [ ] Added 2026-07-13 — Mark stale or superseded non-archived direction and
  proof-summary documents without rewriting archived originals.
- [ ] Added 2026-07-13 — Propagate canonical terminology and corrected theorem
  status through non-archived explainers, research READMEs, and proof summaries.
- [ ] Added 2026-07-13 — Add a lightweight research-doc audit covering row
  domain, rooted/necklace distinction, theorem status, empirical labels,
  canonical links, and archived-source use.
- [ ] Added 2026-07-15 — Classify and repair the broader Markdown link-audit
  backlog (`136` unresolved links at audit time), separating incorrect current
  paths from archived references and genuinely absent generated or
  `working_data/` artifacts.
- [ ] Added 2026-07-13 — Re-read non-archived IA documents after the program
  reorientation and consolidate remaining inconsistencies here.
- [ ] Added 2026-07-14 — Keep the theory-result index synchronized when a
  theorem is proved or its proof status changes; keep open, empirical,
  falsified, and strategic material in the appropriate results, work, or
  directions files.

## P1 — Research Data Stewardship

Added 2026-07-14.

- [ ] Added 2026-07-14 — Add the constrained-$\rho$ and IA width-band artifact
  families to the working-data indexes after the current computation round is
  stable.
- [ ] Added 2026-07-14 — Preserve one factual Markdown summary per multi-run
  probe series, cross-linked to streamed CSVs, logs, checkpoints, and wrappers.
- [ ] Added 2026-07-14 — Keep PDFs untracked and require explicit approval
  before removing any tracked or generated-looking research artifact.

## P2 — High-Value Modernization Debts

Retained 2026-07-14 from the earlier modernization ledger.

- [ ] Added 2026-07-14 — Triage remaining active notebooks and untracked
  references before moving notebooks, stripping outputs, or broadening ignore
  rules.
- [ ] Added 2026-07-14 — Review `archive/version-2.0-snapshot/` for reusable
  results, examples, and regression tests before retiring compatibility code.
- [ ] Added 2026-07-14 — Split `coll_functions.py` and `coset.py` into focused
  typed modules only when tests are added alongside the rewrite.
- [ ] Added 2026-07-14 — Convert valuable notebook assertions into focused
  tests and mark heavyweight optional-dependency tests explicitly.
- [ ] Added 2026-07-14 — Keep plotting/display dependencies outside pure
  mathematical modules and separate graph construction from rendering.
