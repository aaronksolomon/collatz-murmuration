# Research Priorities

Active research queue for Collatz and generalized Collatz exploration. This
document is separate from `TODO.md`, which tracks repository modernization,
workspace cleanup, documentation, and code structure.

Use this list for mathematical experiment sequencing. When a thread produces
stable formulas, helper code, or regression examples, port those artifacts back
into package modules, tests, or focused research notes.

## Current Ranking And Session Policy

The local-ladder proof search has produced a sharp and apparently true
structural conjecture about fixed-row $\rho_{\min}$ geometry, but its immediate
use is not yet clear enough to justify more proof effort.  Treat it as a
parked conjectural theorem and spend the next research cycle on directions that
connect more directly to trajectory behavior, especially $Q_{\text{odd}}$
boundedness and prefix recurrences.

Current working order:

1. **Rho recurrence and $Q_{\text{odd}}$ boundedness.**  Push the prefix
   recurrence
   $x_n=(3^{u_n}/2^n)x_0+\rho(b_1,\ldots,b_n)/2^n$ and the dyadic/Haar
   cascade analysis of $\rho$.  The target is a normalized forcing or
   Lyapunov-style picture for boundedness/non-growth in $Q_{\text{odd}}$, not
   another integer-cycle residue scan.
2. **Symbolic power cosets as algebraic support.**  Use the PCS notebooks and
   `symbolic-power-coset-mining.md` to clarify admissible parity cylinders,
   affine semigroup/coset structure, and symbolic constraints on prefix
   recurrences.  Keep this supporting and formula-driven unless it exposes a
   concrete boundedness or admissibility invariant.
3. **Hercher / Simons augmented conditions and m-cycle structure.**  Revisit
   Hercher-facing work only after the recurrence language is sharpened, or when
   a concrete affine/local-minimum condition can be tested.  The useful target
   remains integer admissibility: order, positivity, spacing, reciprocal-load
   pressure, and verified-threshold size forcing.
4. **Generalized `mx+d` extensions.**  Use generalized maps as comparison
   laboratories to separate Collatz-specific features from generic affine
   recurrence/coset behavior.  This is valuable, but secondary until the
   ordinary `$3x+1$` recurrence picture is cleaner.
5. **Blue Aly / torus mapping project.**  Keep this as a visualization and
   geometric-intuition track for near returns, recurrence drift, and residue
   behavior.  Promote it only if it yields a specific statistic or invariant.
6. **Local ladder theorem.**  Park as a strong conjectural description of
   fixed-row cyclic $\rho_{\min}$ geometry.  Do not spend more proof-search
   effort until it has a clearer role in one of the higher-ranked tracks.

Rationale:

- The dyadic/rho recurrence work is the thread most directly connected to
  noncyclic trajectory behavior.  For cycles, $D=2^n-3^u$ and divisibility
  appear after imposing $x_n=x_0$; for general $Q_{\text{odd}}$ trajectories,
  the central object is the affine prefix forcing term $\rho/2^n$.
- Denominator absorption and $D\mid\rho$ remain useful for integer-cycle
  questions, but they are not the right main target for boundedness of
  nonperiodic $Q_{\text{odd}}$ trajectories.
- PCS/power-coset work is worth preserving because it may supply the algebraic
  language for admissible prefixes and affine cylinders, but it should feed the
  recurrence program rather than become a separate cleanup sink.
- Hercher / Simons, generalized `mx+d`, and torus directions are still
  valuable comparison routes, but they should be activated by concrete
  recurrence, admissibility, or near-return questions.
- AB minimax and local ladder remain useful infrastructure for fixed-row cyclic
  numerator geometry.  They should not drive the next cycle of work unless a
  boundedness or integer-admissibility use appears.

## P1 Sequence Structure Survey

- [x] Reframe the active exploration target after the first AB weighted-survivor
  collapse test failed at reachable rows.
- [x] Build a shared comparison panel for integer near-return windows, random
  fixed-row rational necklaces, balanced-block controls, exact small rows, and
  selected generalized `mx+d` hits or near misses.
- [x] Put local-minimum block summaries next to row, weighted-floor, and residue
  summaries on that panel: $m$, $L-m$, run-pair profiles, block alphabets,
  $(n,u)$, $D$, weighted loss, and $\gcd(D,\rho)$ where feasible.
- [x] Test which statistics separate realized integer windows from broad
  $Q_{\text{odd}}$ parity-word geometry before promoting another narrow proof
  target.
- [ ] Keep the Hercher / Simons leverage question open: ask whether rational
  block extremals, rational negative controls, or residue contrasts suggest a
  concrete integer m-cycle admissibility test.
- [x] Test the local-minimum defect frame from
  `integer-admissibility-defect-program.md`: stratify exact and sampled rows by
  $L-m$ and ask whether absorption, residual distance, or Hercher-facing block
  constraints first push candidates away from the maximal-alternation boundary.
- [ ] Move the active Hercher question to
  `hercher-local-minimum-affine-program.md`: construct the local-minimum affine
  system and study the integer feasible region rather than quotient absorption
  statistics.

Expected artifacts:

- active framing in `docs/research/sequence-structure-survey.md`;
- a compact cross-family survey table or tool, currently
  `tools/sequence_structure_panel.py` with its first note in
  `docs/research/cross-family-sequence-panel.md`;
- a narrowed follow-up only after the panel shows structure surviving the
  integer / rational / generalized contrasts.

Current reading:

- AB minimax remains a structural rational-cycle theorem and fixed-row extremal
  baseline, but the first weighted-loss survivor program did not turn it into a
  small arithmetic survivor class;
- Simons--de Weger and Hercher gain force by staying in the positive-integer
  m-cycle class, where local minima, reciprocal block estimates, verified
  thresholds, and congruence or residue restrictions remain available;
- the broader survey should expose where rational $Q_{\text{odd}}$ geometry is
  informative and where it is only a negative control because integer
  admissibility has been relaxed away;
- the current answer is mostly negative: $Q_{\text{odd}}$ gives clean rational
  coordinates and exact residue tests, but the observed integer constraints
  appear to live in the carry-back from rational coordinates to positive
  integer trajectory cylinders;
- the next route should stop asking for better $\gcd(D,\rho)$ statistics and
  instead ask whether the local-minimum affine system imposes size, ordering,
  spacing, or feasibility constraints when $m$ is large.

## P1 Integer Near-Return Survey

- [x] Scan medium-size integer excursions for pairwise near returns before the
  orbit falls below its starting value.
- [x] Rank the best near-return windows by absolute and relative endpoint gap.
- [x] Compare their cyclicized parity windows with same-row AB words where the
  AB model applies.
- [x] Decide whether pairwise integer near returns give a useful lower-end
  benchmark for what an AB-style verified-range argument must beat.
- [ ] Profile each promising row by the best realized return score and the
  largest AB floor ratio among comparably good long positive windows.
- [x] Add candidate-count and AB-floor quantiles to those row profiles so
  sparse long-row supply is not confused with a falling high-floor frontier.
- [ ] Improve positive long-row supply before interpreting the row $(317,200)$
  AB profile: either condition seed scans on sufficiently long large excursions
  or use a large-endpoint window rule that keeps nontrivial trajectory tails.
- [x] Run a controlled weighted-defect pilot around AB / mechanical words to
  distinguish weighted-loss drops from harmless centered-range excursions.
- [x] Add a rooted weighted-prefix pilot: AB-anchored recovery times and AB
  prefix-deficiency depth/area at the minimum-weight root.
- [x] Compare that pilot against the retained high-floor positive near-return
  survivor tables for rows $(65,41)$, $(149,94)$, and $(233,147)$.
- [x] Test whether weighted-loss and minimum-root early-mass filters collapse
  exact small-row and sampled larger-row survivors into an AB / mechanical
  language.
- [ ] Revisit broader weighted-loss or root-exposure statistics only if the
  sequence-structure survey shows a cross-family reason to sharpen that lens.
- [ ] Separate row arithmetic from word supply: estimate how often above-seed
  excursions realize the next positive and negative convergent-row candidates.
- [ ] Test whether an affine return-error inequality plus extremal bounds on
  the additive term can exclude some bad rows before a wide search.

Expected artifacts:

- reviewed integer-survey notes in `docs/research/near-neutral-trajectories.md`;
- reusable near-return diagnostics in `collatz.bridge_analysis` or `tools/`;
- focused row-profile tables for positive near returns after the medium-size
  survey metric is understood.

Current reading:

- the first scans make pairwise near returns a useful empirical lower-end
  benchmark, because the best long positive returns found so far sit well below
  the same-row AB floor;
- that does not yet measure the hardest AB-facing case. The next statistic is
  adversarial within each row: among long positive windows whose endpoint return
  is still competitive, how large can the cyclic AB-floor ratio remain?
- special rows predict return-error supply, but supply alone is not an
  exclusion theorem because the additive term can compensate for multiplicative
  row drift;
- the first AB defect pilot says coherent delayed recovery is expensive, but
  one giant drop saturates and repeated sorted drop/recovery blocks can become
  cheaper rather than additive.  The next statistic must track rooted weighted
  prefix suppression before recovery;
- the first AB-anchored recovery panel does track the retained survivors:
  above-seed row-$(233,147)$ witnesses are much slower to recover AB-scale
  prefix mass than row-$(65,41)$ survivors, while the denser row-$(233,147)$
  fixed-floor side table is milder;
- the first survivor-class tractability test is negative at reachable scales:
  exact rows regain nearby non-AB tight survivors by row $(18,11)$, shallow
  AB-local swaps keep low-loss `00` defects on the larger near-neutral rows,
  and random AB-band samples do not collapse to the upper mechanical AB word
  under the current weighted-loss plus early-mass filters.

## P1 Row-Guided Generalized Cycles

- [x] Run an initial bounded scan of promising `(m,n,u)` rows where
  `|2^n-m^u|` is small or factor-rich.
- [x] Compare `d_min(b;m)` hit rates against random-residue baselines.
- [x] Use rare low-offset `mx+d` cycles to probe structured near misses.
- [x] Record the first reviewed examples needed to choose follow-up row
  families.
- [x] Extend the comparison around the `m=5`, `(7,3)` and `(14,6)` rows with
  prime-denominator controls.

Expected artifacts:

- structured tables or CSVs under `tmp/` until they are reviewed;
- reviewed survey notes in `docs/research/generalized-cycle-row-guided-hits.md`;
- reusable scanner improvements in `tools/` when behavior stabilizes;
- tested helper functions in `collatz/` only after their contracts are clear.

Related current tools:

- `tools/probe_generalized_cycle_rows.py`
- `tools/search_generalized_cycle_hits.py`
- `tools/classify_generalized_cycles.py`
- `tools/probe_cycle_obstructions.py`
- `tools/profile_generalized_factor_absorption.py`
- `tools/profile_generalized_factor_neighborhoods.py`

Current reading:

- the `m=5`, `(14,6)` row shows prime-level absorption close to random
  baselines;
- its low-offset words form a thin one-swap subgraph rather than a broad local
  search basin;
- generalized rows remain useful comparison laboratories, but not evidence that
  direct $Q_{\text{odd}}$ residue probing will bound ordinary cycles.

## P1 Structured Hit Tables

- [x] Build an initial structured hit table for rare generalized cycles.
- [ ] Include `m`, `(n,u)`, $D$, factorization, $\rho$,
  $\gcd(D,\rho)$, `d_min`, parity word, coordinates, sign, height, and simple run/AB
  summaries.
- [ ] Keep random-baseline comparisons next to observed hit tables so apparent
  structure is not overread.
- [ ] Promote a reproducible comparison table once row-level baseline and
  word-structure summaries are in place.

Expected artifacts:

- reviewed table schema in `docs/research/` or `tools/`;
- small reproducible smoke examples in tests if table-building logic becomes
  reusable package behavior.

## P2 $Q_{\text{odd}}$ Denominator Persistence

- [x] Record the current status of the $Q_{\text{odd}}$ route as infrastructure
  and negative control rather than the active cycle-bound path.
- [ ] Revisit the $Q_{\text{odd}}$ denominator-persistence thread after the
  row-guided generalized-cycle scanner has produced enough examples to compare.
- [ ] Separate elementary prime divisibility of `2^n - 3^u` from the
  Collatz-specific question of which factors survive in reduced rational
  cycle denominators.
- [ ] Look for reusable examples from rational notebooks before extending the
  search.
- [ ] Track the broader rational boundedness question separately: whether every
  $x \in Q_{\text{odd}}$ has a bounded or eventually periodic accelerated
  orbit.

Related notes:

- `docs/notebook-theme-map.md`
- `docs/research/cycles.md`
- `docs/research/speculative-geometry-idea-space.md`

## P2 AB Minimax and Cycle-Bound Follow-Up

- [ ] Treat the AB minimax theorem, finite bound, and exact tools as preserved
  infrastructure while the active exploratory target broadens to sequence
  structure and integer admissibility.
- [ ] Revisit the AB minimax/cycle-bound program only after newer cyclic
  quotient, $\gcd(D,\rho)$, generalized `mx+d`, or m-cycle block evidence
  exposes a sharper admissible class.
- [ ] Feed the integer near-return row profiles into that revisit: compare AB
  floor ratios at fixed positive rows against the verified-range scale rather
  than reading only the easiest low-floor examples.
- [ ] Treat the current word-frequency route as a negative result unless a
  stronger weighted-drop or arithmetic survivor-class statement replaces it.
- [ ] Treat minimum-root weighted loss plus the first AB-timed early-mass
  filters as diagnostics, not a survivor-class collapse theorem, unless a
  sharper constraint changes the sampled AB-band behavior.
- [ ] Check whether AB-balanced words correlate with unusually small `d_min`
  or absorbed denominator factors.
- [ ] Fold `ab-minimax-cross-session-insights.md` into
  `ab-minimax-development-notes.md` where useful, especially the
  ballot-condition and BA-to-AB transfer observations.
- [ ] Keep theorem/proof edits in standalone research notes, not notebooks.

Related notes:

- `docs/research/ab-minimax-proof.md`
- `docs/research/ab-minimax-development-notes.md`
- `docs/research/cycle-length-bound-proof.md`
- `docs/research/cycle-length-bounds-reference.md`

## P3 Analytic Residue Bridge

- [x] Survey analytic viewpoints for the finite cyclic constraint
  $D\mid\rho_k(b)$: Fourier analysis on $\mathbb Z/D\mathbb Z$, primewise
  $p$-adic structure, transfer operators for weighted word sums, and adelic
  packaging of Archimedean near-neutrality with finite residue constraints.
- [x] Identify the concrete object to estimate before invoking a broader
  analogy: a structured high-floor word class and the distribution of its
  cyclic numerators modulo prime-power factors of $D$.
- [x] Prefer a small testable bridge over a broad ungrounded analogy: one prime
  factor, one structured word family, one residue-distribution question.

Related notes:

- `docs/research/analytic-embedding-literature-map.md`
- `docs/research/analytic-residue-bridge.md`
- `docs/research/cycles.md`
- `docs/research/near-neutral-trajectories.md`
- `docs/research/cyclic-matrix-lattice-program.md`
- `tools/probe_residue_families.py`

## P2 Notebook Direction Mining

- [x] Mine the symbolic power-coset notebooks for research directions that have
  not yet been represented in the active thread map.
- [ ] Mine the less-explored partition-layer, sequence-parity, tree, and
  rational notebooks for research directions that have not yet been represented
  in the active thread map.
- [ ] Promote only concrete questions, stable formulas, or reproducible
  examples; leave notebook-only exploratory sprawl out of the research queue.

Related notes:

- `docs/notebook-theme-map.md`
- `docs/notebook-inventory.md`
- `docs/research/thread-map.md`
- `docs/research/symbolic-power-coset-mining.md`
