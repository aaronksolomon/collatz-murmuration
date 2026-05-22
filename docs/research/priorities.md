# Research Priorities

Active research queue for Collatz and generalized Collatz exploration. This
document is separate from `TODO.md`, which tracks repository modernization,
workspace cleanup, documentation, and code structure.

Use this list for mathematical experiment sequencing. When a thread produces
stable formulas, helper code, or regression examples, port those artifacts back
into package modules, tests, or focused research notes.

## Current Ranking And Session Policy

The first AB-facing weighted-survivor collapse program has been tested enough to
park it as the active route to a stronger cycle bound.  The open direction is
broader, but it should stay empirical and comparable rather than diffuse.

Current working order:

1. Build the cross-family sequence panel before promoting another narrow proof
   target.
2. Use the panel to choose a small analytic residue pilot for cyclic numerators:
   one row, one prime-power factor of $D$, and one structured word family
   compared against fixed-row controls.
3. Mine the rational and $\rho$ notebooks for denominator-persistence examples,
   residual identities, and regression cases that can feed the panel or the
   residue pilot.
4. Keep row-guided generalized `mx+d` hit tables as the positive comparison
   laboratory for denominator absorption and near-miss structure.
5. Return to Hercher / Simons-style integer admissibility only when a block,
   residue, or trajectory statistic survives the rational / integer /
   generalized contrasts strongly enough to carry back into the positive
   integer m-cycle setting.

Rationale:

- AB minimax remains useful infrastructure: it gives a rational fixed-row
  extremal baseline, exact weighted-floor diagnostics, and a boundary word
  family to compare against.
- The next useful object is a comparison surface joining integer trajectories,
  rational fixed-row geometry, exact small rows, and generalized closures.  A
  statistic that is only sharp inside one relaxed family is not yet a bound
  target.
- The analytic opening is concrete only after the cyclic residue object is
  fixed.  Torus, cyclotomic, solenoidal, transfer-operator, or adelic language
  should first explain a finite question about
  $\rho_k(b)\pmod{p^a}$ on a structured word family, not replace that question
  with a broad analogy.
- Notebook mining should promote formulas, examples, and new questions rather
  than postpone research behind bulk cleanup.  The rational / $\rho$ notebooks
  are the first mine because denominator persistence and residual formulas
  already touch the cyclic quotient and analytic-residue threads.

## P1 Sequence Structure Survey

- [x] Reframe the active exploration target after the first AB weighted-survivor
  collapse test failed at reachable rows.
- [x] Build a shared comparison panel for integer near-return windows, random
  fixed-row rational necklaces, balanced-block controls, exact small rows, and
  selected generalized `mx+d` hits or near misses.
- [ ] Put local-minimum block summaries next to row, weighted-floor, and residue
  summaries on that panel: $m$, $L-m$, run-pair profiles, block alphabets,
  $(n,u)$, $D$, weighted loss, and $\gcd(D,\rho)$ where feasible.
- [ ] Test which statistics separate realized integer windows from broad
  $Q_{\text{odd}}$ parity-word geometry before promoting another narrow proof
  target.
- [ ] Keep the Hercher / Simons leverage question open: ask whether rational
  block extremals, rational negative controls, or residue contrasts suggest a
  concrete integer m-cycle admissibility test.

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
  admissibility has been relaxed away.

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
- [ ] Compare `d_min(b;m)` hit rates against random-residue baselines.
- [ ] Use rare low-offset `mx+d` cycles to probe structured near misses.
- [x] Record the first reviewed examples needed to choose follow-up row
  families.
- [ ] Extend the comparison around the `m=5`, `(7,3)` and `(14,6)` rows with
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

## P2 `Q_odd` Denominator Persistence

- [ ] Revisit the `Q_odd` denominator-persistence thread after the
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

- [ ] Mine the less-explored partition-layer, sequence-parity, tree, older
  symbolic-transform, and rational notebooks for research directions that have
  not yet been represented in the active thread map.
- [ ] Promote only concrete questions, stable formulas, or reproducible
  examples; leave notebook-only exploratory sprawl out of the research queue.

Related notes:

- `docs/notebook-theme-map.md`
- `docs/notebook-inventory.md`
- `docs/research/thread-map.md`
