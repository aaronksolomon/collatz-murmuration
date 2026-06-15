# Research Notes

This directory holds the current written source of truth for the cycle-related
research threads.  Notebooks remain research artifacts, but reusable formulas,
named results, and status summaries should be reflected here.

## Cycle Program

- `priorities.md` tracks the active research queue separately from repository
  modernization tasks in `TODO.md`.
- `thread-map.md` summarizes the durable research themes extracted from the
  notebook inventory and points to the current source notes.
- `cycles.md` gives the rational-cycle framework, integer criterion, package
  routine map, and current cycle-length status.
- `ab-minimax-proof.md` contains the current proof of the AB minimax theorem.
- `ab-minimax-development-notes.md` preserves the exploratory route, proof
  attempts, and supporting observations behind the theorem.
- `ab-minimax-cross-session-insights.md` preserves newer proof observations
  promoted from `tmp/`, including ballot-condition and BA-to-AB transfer ideas
  that may be folded into the development notes later.
- `cycle-length-bound-proof.md` gives the concise finite-range proof through
  $114{,}208{,}327{,}603$ under the current $2^{71}$ verification threshold.
- `cycle-length-bound-standalone.md` is a more paper-like version of that
  finite-range result.
- `cycle-length-bounds-reference.md` preserves the longer computational and
  continued-fraction development notes.
- `cyclic-matrix-lattice-program.md` records the sparse cyclic matrix /
  integer-lattice formulation of cycle candidates, including the Smith normal
  form observation and possible experiment paths.
- `generalized-cycle-row-guided-hits.md` records the first reviewed
  cross-multiplier row-guided `mx+d` hit survey and the factor-absorption
  follow-up questions it exposes.
- `3xq-cycle-fiber-map-primitive-small.md` records the exact primitive-word
  map to least `3x+q` offset fibers for `n <= 12`, with a Bokeh HTML view and
  a first Hercher-generalization read.
- `theoretical-overview-map.md` gives a high-level map of the current
  obstruction picture: symbolic dynamics, cyclic quotients, denominator
  arithmetic, generalized `mx+d` probes, and analogies with larger
  Diophantine problems.
- `q-odd-status.md` records the current conclusion that $Q_{\text{odd}}$ and
  the $\mathbb{Z}/D\mathbb{Z}$ normal form are useful infrastructure and
  negative controls, but are parked as the main route to a stronger
  cycle-length bound.
- `qodd-boundedness-recurrence.md` records the sharper noncyclic boundedness
  reformulation: after powers of $3$ are stripped from the denominator,
  $Q_{\text{odd}}$ decomposes into fixed-denominator numerator fibers
  `p -> p/2` or `(3p+q)/2`, with parity-cylinder and block recurrences as the
  main experimental handles.  Its current conclusion is negative for direct
  boundedness: the rational problem is not easier than integer Collatz, so the
  useful residue is the exact fiber/block language it supplies.
- `hercher-qodd-bridge-directions.md` records corrected follow-up directions
  for connecting $Q_{\text{odd}}$ / cyclic quotient coordinates to
  Hercher--Simons rise/fall block systems.
- `hercher-local-minimum-affine-program.md` records the next Hercher-facing
  direction after parking denominator-absorption statistics: study the
  local-minimum affine system with integer, positivity, ordering, and
  size-forcing constraints.
- `integer-admissibility-defect-program.md` records the broader defect
  program around local-minimum count $m$, descent defect $L-m$, and the
  question of whether integer admissibility pushes words away from the
  maximal-alternation boundary.
- `trajectory-structure-supply.md` records the broad integer trajectory-window
  supply model: row large-deviation cost, fixed-row-like $m$ supply, AB floor /
  Haar-loss placement tails, and endpoint return as a later filter.
- `integer-tree-cylinder-program.md` records the focused integer-supply /
  cylinder / tail-cap program.  Its latest appends include the entry-scale
  counter spikes, the triangular residue counter that reaches row `(317,184)`,
  the symbolic correction-distribution refresh, the coupled scale/cap frontier,
  and the cylinder-conditioned scale/cap replay.  Current read: named cylinders
  are useful supply strata but not a standalone symbolic-tail mechanism; the
  main proof-facing route is now recurrence-backed scale/cap certification plus
  a finite-minimum/integrality cutoff.
- `ab-h2-large-row-deficit-proof.md` is the concise proof-facing note for the
  row-scaled AB-local Hamming-`2` candidate-minimum deficit.  It records the
  current large-row template envelope, the finite small-block audit boundary,
  and the Green-kernel / AB-well coordinates that make the result tractable.
- `ab-green-floor-loss-program.md` is the standalone review-facing program note
  for the AB Green floor-loss direction.  It gives the Collatz cycle context,
  the observed row-scaled AB floor-loss signal, the recurrence / Green-kernel
  and H2 foundations, the move beyond Hamming distance, and the main open
  integer-contact challenge.
- `h2-algebraic-formalization-program.md` records the algebraic formulation
  program behind the H2 mechanics: cyclic word modules, AB necklaces, Green
  kernels, defect transport, and structural word-algebra literature directions.
- `supplied-floor-bound-scenarios.md` records the first best-case cycle-bound
  implications of the observed integer-supplied AB-floor trend, including
  constant-ceiling sensitivity, exponential-floor scenarios, and the active
  long-running row-floor scans.
- `step3-integer-supply-spike.md` is the active append-style log for the
  integer-contact spike: falsifiable supplied-floor hypotheses, word-preserved
  probes, and the route toward a theorem-capable Step 3 invariant.
- `analytic-residue-bridge.md` records the first analytic / adelic detour for
  the cyclic numerator residue problem and narrows it to primewise residue
  distribution on structured high-floor word families.
- `analytic-embedding-literature-map.md` preserves the broader search mine
  behind that detour: direct Collatz-adjacent references, non-Collatz analytic
  ambient spaces for finite cyclic residues, and an intuitive ranking for later
  exploration.
- `torus-directions.md` records a prospective visual/analytic direction using
  $(\{\log_2 N\},\{\log_3 N\})$ torus coordinates as an empirical comparison
  surface for near-return witnesses, generalized cycles, and residue/Fourier
  questions.
- `sequence-structure-survey.md` is the current broadened exploration frame:
  compare local-minimum blocks, row supply, rational floor geometry, weighted
  profiles, residues, and generalized-map contrasts before starting another
  narrow bound path.
- `cross-family-sequence-panel.md` records the first shared panel artifact,
  starter commands, and the analytic-residue handoff from the broadened survey.
- `symbolic-power-coset-mining.md` records what to preserve from the symbolic
  power-coset notebooks before the Hercher local-minimum affine restart:
  parity-cylinder expansion, generalized `T_{m,k}` formulas, and small
  congruence-condition examples.
- `rho-dyadic-affine-cascade.md` records the shifted-$\rho$ dyadic affine
  cascade extracted from the rational notebooks, the compact recurrence
  overview, and the relevant random-affine / cascade / Haar-Walsh literature
  context.
- `rho-fixed-row-cascade-analysis.md` records the active recurrence-side
  analysis split out from the cascade overview: exact product-tail comparison,
  fixed-row moment DP, near-critical row scans, and the Hercher-facing
  high-frontier effective-diffuseness target.  Under the local-ladder working
  assumption, adversarial searches currently support the conservative theorem
  target $R\ge 0.90 \Rightarrow E/m\ge 0.80$, where $E$ is the inverse-Simpson
  effective Hercher block count; fixed small top-$k$ concentration bounds are
  rejected.
- `rho-local-ladder-proof-work.md` extracts the current local-ladder proof
  search from the dyadic cascade thread: oriented transfers, centered-walk
  slack, primitive-row proof, and the remaining nonprimitive obstruction.  The
  theorem is now treated as a working conjecture for the Hercher-$\rho$ bridge;
  proof closure should resume if that bridge proves useful.
- Knight's 2026 "Collatz high cycles do not exist" result should be kept in
  mind as nearby literature for the high-$\rho$ / balanced-word layer: it
  identifies rational high-cycle parity vectors with upper Christoffel words
  and proves those rational high cycles are not integer cycles.  The current
  project-local bridge should therefore focus on the intermediate admissibility
  diagnostics around $\rho_{\min}$ frontiers, block-term concentration, and
  integer near-return windows rather than claiming novelty for the balanced
  high-cycle structure itself.
- `knight-high-cycle-bridge.md` records the detailed mapping from Knight's
  high-cycle notation into the repository's $\rho/(2^n-3^u)$ coordinates and
  lists the next Christoffel-distance, reverse-root, and Hercher-block overlay
  experiments.
- `rho-divisibility-tree-probe.md` records the first exact small-row placement
  test for $D\mid\rho$ and $\gcd(D,\rho)$ inside the fixed-row $\rho_{\min}$
  ascent landscape.  The current result is negative: primitive exact hits are
  absent in the checked positive rows, and partial absorption is broadly
  distributed rather than concentrated near the Christoffel/high-$\rho$
  frontier.

## Parked Extensions

- `hercher.md` summarizes why Hercher-style integer admissibility is stronger
  than the direct AB envelope, records why a naive Hercher + rational minimax
  hybrid is not enough, and keeps open the narrower question of whether rational
  block contrasts can feed back into an integer m-cycle admissibility test.
- `hercher2.md` studies extra-zero distance from the AB boundary and records
  why long descent structure alone only gives constant-factor penalties unless
  stronger discrepancy information is available.
- `near-neutral-trajectories.md` studies near-neutral integer windows,
  pairwise integer near returns, bridge-range ideas, and the weighted AB defect
  pilot. It now records the negative survivor-collapse test that parks the first
  AB weighted-loss route as an active bound program; the newer AB-neighborhood
  weighting refinement is tracked in `integer-tree-cylinder-program.md`.
- `../notebook-theme-map.md` records the side interest in realized
  power-collision denominators: prime divisibility of $2^m - 3^u$ is elementary,
  but the rational-cycle question is which collisions are realized by
  $Q_{\text{odd}}$ cycles and survive denominator reduction. The inverse
  version asks whether, given an odd prime $p \ne 3$, one can find or bound a
  rational orbit/cycle whose reduced eventual-cycle denominator is divisible by
  $p$.
- The same notebook map also flags a broader rational boundedness search:
  whether every $x \in Q_{\text{odd}}$ has a bounded/eventually periodic
  iterate orbit.  The current fiber reduction makes this a harder extension of
  integer Collatz rather than a simpler route, so it is parked except for
  reusable parity-cylinder and block-recurrence formulas.
- `speculative-geometry-idea-space.md` condenses the old Claude / GPT geometry
  conversation into a practical map of possible finite experiments: modular
  gluing, AB skeletons, matrix-product encodings, symbolic counts, and rational
  denominator persistence.

## Archive

- `archive/` contains older linear-system and letter-form notes retained for
  context.
- `archive/research-doc-reorg-plan-2026-05.md` preserves an older plan for
  reorganizing the cycle, AB minimax, and cycle-length-bound research notes.
- `archive/2026-06-08-gpt5.5-search-ideas-convo.md` preserves the GPT-5.5
  conversation behind the formal-cycle geometry candidate explorations now
  promoted to `thread-map.md`.
- `archive/ab-h2-deficit-proof-sequence.md` preserves the long Hamming-`2`
  proof-search sequence behind the concise large-row proof note.
- `archive/speculative-geometry-convo-archive/` contains the original spread-out
  Claude / GPT conversation files that were condensed into
  `speculative-geometry-idea-space.md`.
- Local PDFs are references and should remain untracked unless explicitly
  approved for version control.

## Data Outputs

- `../../working_data/` is the persistent local output area for search reports,
  large tables, exploratory plots, and repeated seed sweeps that should survive
  across sessions but remain untracked.
- `../../data/` is the tracked curated-data area for small reviewed summaries
  that docs or tests should preserve with the repository.
- `../../tmp/` remains disposable scratch.  Promote useful results from `tmp/`
  to `working_data/` during active evaluation, and from `working_data/` to
  `data/` only after they are small, reviewed, and documented.

## Speculative Material

`speculative-geometry-idea-space.md` is the working reference for speculative
geometry ideas. Treat it as an experiment queue and vocabulary map, not as an
active theorem pipeline comparable to the cycle-minimax or finite-bound work.
