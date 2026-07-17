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

## P0 — IA AB-Isolation And Structural Amplification

Added 2026-07-14.

Objective: obtain a row-uniform algebraic exclusion of nontrivial integer-cycle
words.  The working loop is

```text
tractable exact data
  -> identify the obstruction mechanics
  -> formulate and prove the structural theorem
  -> extend it uniformly to all rows
  -> close integer admissibility.
```

The repository's current proof architecture is replaceable.  Existing theorems
must be used under their proved hypotheses, but future research is not confined
to those hypotheses or routes.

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
- [ ] Added 2026-07-16 — Complete and review the 120,000-word replicated
  overnight exclusion panel across five rows near $10^6$ and five near
  $10^7$; compare seed replication, row-phase variation, simultaneous
  quantile bands, and the distribution of $nr$ before promoting a summary.
- [x] Added 2026-07-16 — Formally derive from R35–R36 the dyadic bridge-mass
  ceiling
  $m(L)/m_A < 4\Lambda_{n,u}Q_2(L)/S_u(\Lambda_{n,u})$, audit root
  conventions, and promote it only after proof review.
- [ ] Added 2026-07-16 — Determine whether $Q_2(L)$ is tight under uniform
  fixed-row supply and under one controlled integer-supply sampler, and whether
  it explains the observed $C/n$ bulk floor scale.
- [x] Added 2026-07-16 — Extract the uniform-word median zones at rows 149,
  317, and 1024; record complete structural features, selected bit/bridge
  profiles, exact Green diagnostics, and the low-height layer decomposition.
- [ ] Added 2026-07-16 — Compare matched low, median, upper-bulk, and tail
  quantile bands on held-out uniform rows; estimate the joint $N_h$ profile and
  identify a probabilistic condition that makes $Q_2(L)$ tight.
- [ ] Added 2026-07-16 — Build a controlled supplied-versus-uniform panel with
  identical rows, fixed return-quality and scale gates, declared sample
  budgets, word-level streaming records, and DKW or tail-appropriate
  uncertainty.
- [ ] Added 2026-07-16 — Prove deterministic easy-class ceilings from bounded
  $Q_2(L)$ or low-level counts $N_h(L)$, then tabulate exactly which
  continued-fraction and semiconvergent rows those ceilings discharge below a
  symbolic basin $X$.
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
- [ ] Added 2026-07-16 — Determine how far W5 discharges growing block counts
  after the exact basin product is imposed, and develop discrepancy or
  bridge-height control for the remaining linear-block regime $k=\Theta(u)$.
- [ ] Added 2026-07-16 — Before the next GPT-5.6 theory push, update
  `tnh-gen`'s model registry and reasoning-effort shaping for Sol/Terra/Luna,
  add focused compatibility tests, and complete a low-cost Sol smoke run.
- [ ] Added 2026-07-16 — Prove a high-floor localization theorem sending the
  complement of the easy bulk into bounded RLL/H2/H4 shells or controlled
  laminar-token families, with singleton and interval tails handed to the
  constrained-$\rho$ arithmetic front.
- [ ] Added 2026-07-16 — Treat $C/n$ as a row ceiling only through the checked
  product $C m_A/n<X$; determine what stronger decay or Diophantine input is
  required for any remaining asymptotic basin tail.

### Algebraic obstruction program

- [x] Added 2026-07-15 — Split the cycle-facing wall into rank-zero closure,
  universal first-defect pinning, a prefix–bulk–suffix wall,
  mechanical-residue obstruction, and the total rooted-plus-rotation basin
  wall.
- [ ] Added 2026-07-15 — Determine how rooted loss, root competition,
  primitivity, legal laminar structure, residue compatibility, cyclic closure,
  and carry/contact structure cooperate beyond the unrestricted $O(m_A/u)$
  wall.
- [x] Added 2026-07-14 — Prove that every legal singleton bridge is primitive.
- [x] Added 2026-07-14 — Classify the canonical maximum-plateau tie-break for
  singleton bridges, the remaining refinement of the rooted rank-one theorem.
- [ ] Added 2026-07-14 — Determine whether the stronger claim that the least
  positive canonical bridge is always singleton is needed by the obstruction;
  do not pursue it merely to strengthen the finite C2 observation.
- [x] Added 2026-07-14 — Derive exact one-interval and two-token
  syndromes, including their legal nesting/disjointness and residue formulas.
- [x] Added 2026-07-15 — Prove R16–R17: universal first-defect valuation,
  exact arithmetic-band pinning, $p=1$ exclusion, and the equivalent
  first-loss-cylinder congruence for every nonzero legal bridge.
- [ ] Added 2026-07-15 — Apply the universal power-of-two factor to singleton,
  interval, and rank-two families while retaining their odd-part syndromes.
- [ ] Added 2026-07-15 — Analyze the pinned band representative along
  continued-fraction, semiconvergent, or determinant rays, including
  small-representative exceptions and comparison with the last band above
  $2^{71}$.
- [ ] Added 2026-07-15 — Formulate the F8 prefix–bulk–suffix wall symbolically
  for arbitrary $\alpha<1/3$.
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
- [ ] Added 2026-07-15 — For a response-classified residual family only, audit
  whether R31 maps into existing parent-anchor or Green coordinates under
  proved factor, phase, and coverage hypotheses.
- [x] Added 2026-07-15 — Prove and index R32's cycle-facing weighted-support
  budget and R33's standard-pair residual divisibility/sign corollary.
- [ ] Added 2026-07-15 — On the same singleton or bounded-rank family used by
  the response front, prove the exact interface between F8's fixed quarter bit
  cap and one of the mechanical contacts bracketing $\lceil n/4\rceil$.
- [ ] Added 2026-07-15 — Seek a common scalar identity connecting the
  singleton/interval clearance numerator to the pinned loss progression,
  $K_B$, or $\Xi(U,V)$, so the two active fronts meet in an exact
  empty-intersection theorem.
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
- [ ] Added 2026-07-16 — Prove or refute that every R34 maximizing phase lies
  in the intrinsic cylinder
  $0<N-\log_2(3/2)L<n-u\log_2 3$ or an explicit seam/contact exception set.
- [ ] Added 2026-07-16 — Extend R40 to $\delta=z-1$ and fixed boundary
  distances $2,3,\ldots$ using R39, prime-factor classification, or exact
  companion recurrences; do not run an unstructured residue census.
- [ ] Added 2026-07-16 — Derive the quotient-Knight singleton residual modulo
  $2^{n/d}-3^{u/d}$ for $d=\gcd(n,u)>1$, including the localized defect block.
- [ ] Added 2026-07-16 — Test whether the adaptive Layer 2 cylinder restricts
  $\min(\delta,z-\delta)$ to a bounded or recursive return family.
- [ ] Added 2026-07-15 — Classify R34's maximizing singleton phases only to
  the extent needed to identify a small arithmetic-facing contact/cut set.
- [ ] Added 2026-07-16 — For one interval and two laminar tokens, use R35's
  exact Green superposition to classify the remaining inverse-gauge, cyclic-
  minimum, and arithmetic effects; there is no Green interaction term to
  prove.
- [ ] Added 2026-07-15 — For residual quarter factors only, derive an
  intercept-aware Ostrowski/return-word recurrence for $(R,H,\Xi,K_B)$.
- [ ] Added 2026-07-15 — Extract an explicit uniform ceiling onset for
  quarter-cap modulus domination; keep this elementary onset distinct from
  F8's unresolved Baker onset.
- [ ] Added 2026-07-15 — Prove or refute the cycle-facing suffix-gap implication
  $h_k<2^{B_k}\Rightarrow h_k<2^{71}$ using its forced zero-carry and
  cross-radix structure.
- [ ] Added 2026-07-15 — For any suffix-gap survivor, classify whether the
  pinned residual $K_B$ is representable by a legal AB prefix.
- [x] Added 2026-07-15 — Audit the proved asymptotic low-entry theorem and
  prove F8: aligned low entry at the canonical bridge root, with a zero-address
  tail and suffix-singleton pinning whenever $3B+C<n$.
- [ ] Added 2026-07-15 — After the prefix–bulk–suffix obstruction selects the
  cap fraction $\alpha$, extract its numerical Baker/irrationality onset and
  compare it with the imported Hercher cycle domain.
- [x] Added 2026-07-15 — Send a self-contained manual-chat theory-agent
  handoff containing the current proved algebra, neutral width-and-band data,
  IA-G4/IA-S5 debts, and current directions/debt matrix for algebraic work and
  an independent program review.

### Directed finite computation

- [ ] Added 2026-07-15 — Build the R34 singleton dangerous-phase atlas only if
  its exact nested candidate sets compress the quarter/contact coordinates
  that the arithmetic front must test; emit first counterexamples and winner
  signatures rather than a range-only census.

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
- [ ] Added 2026-07-15 — After a pinned-representative ray recurrence or a
  mechanical-suffix residue family is specified, define a neutral finite panel
  with exact fields and an obstruction predicate before launching computation.
- [ ] Added 2026-07-15 — If an eventual uniform theorem begins above
  $u=1.375\times10^{11}$, specify and run a streaming finite certificate only
  for the intervening theorem-defined domain, then return that certificate
  packet for theory review.

The intended closure architecture is a uniform obstruction forcing some
coordinate below a symbolic finite basin cutoff $X$, followed by a finite
closure certificate. The current Barina and Hercher bounds provide the
strongest available numerical instantiation but should not determine the
response theorem. A new finite certificate is conditional, not a default
stage.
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
- [ ] Added 2026-07-15 — Promote the interim directions to a stable current
  architecture only after the pinned-representative or prefix–bulk–suffix
  obstruction is established beyond the proposal stage.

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
