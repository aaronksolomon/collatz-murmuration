# Research Thread Map

High-level map of the main research directions represented by the notebooks,
tools, and research notes. The detailed notebook-by-notebook triage remains in
`../notebook-theme-map.md`; this note records the durable themes that should
guide documentation and extraction work.

## Active $\rho$ Recurrence / Haar Cascade

Core question: what can be proved about the shifted $\rho$ recurrence itself,
before denominator divisibility and integer admissibility are reintroduced?

Current framing:

```text
rho is the structured object;
D | rho and realized integer near-returns behave like a sparse residue overlay.
```

The active route is therefore to push the dyadic affine cascade, Haar/Walsh
recurrences, and row-conditioned moment theory as far as possible.  Hercher /
Knight and integer-admissibility probes are retained as negative controls and
future overlay questions, not the main signal search.

Current written source:

- `rho-dyadic-affine-cascade.md`
- `rho-fixed-row-cascade-analysis.md`
- `integer-supply-cross-domain-program.md`
- `rho-divisibility-tree-probe.md`
- `qodd-boundedness-recurrence.md`
- `knight-high-cycle-bridge.md`
- `hercher-local-minimum-affine-program.md`

Current tool/package surface:

- `collatz.rho_cascade`
- `tools/probe_rho_divisibility_tree.py`
- `tools/probe_rho_integer_tree.py`
- `tools/probe_knight_near_frontier.py`
- `tools/probe_hercher_local_affine.py`

Current recurrence-side read:

- the shifted coordinate $F=(2^{n+3}-\rho)/3^u$ has exact two-branch affine
  recursion;
- the mean-normalized layer $G_k=F_k/(4/3)^k$ is an exact dyadic martingale by
  pair averaging;
- typical branch paths contract because the random multiplier has
  $E[\log A]<0$, while the layer mean is carried by rare zero-heavy histories;
- fixed-row conditioning can now be computed by dynamic programming over
  one-count, giving exact moments without enumerating all words;
- assuming local ladder, the current Hercher-facing high-frontier probe gives a
  conservative effective-diffuseness theorem target: for
  $R=\rho_{\min}/\rho_{\min,\text{AB}}\ge 0.90$, the normalized effective
  Hercher block count $E/m$ appears bounded below by $0.80$.  Adversarial
  `min-eff` searches through rows up to `(240,151)` have not broken this
  constant; fixed small top-$k$ concentration bounds are rejected.

Current integer-admissibility read:

- `rho-divisibility-tree-probe.md` and `probe_rho_integer_tree.py` indicate that
  $\rho$ geometry organizes numerator height, but $D\mid\rho$ and near-return
  integer placement mostly behave as a denominator/residue overlay;
- `tools/probe_generalized_fiber_divisibility.py` extends this to generalized
  odd-multiplier maps: every word has an exact least offset
  $q_0=|2^n-m^u|/\gcd(|2^n-m^u|,\rho_m)$, but low $q_0$ is not consistently
  predicted by the current $\rho$-height, block-diffuseness, local-minimum, or
  run statistics;
- the available Hercher/Knight panels show weak, conditional signals at best,
  probably from complex coupling between word shape and residue classes;
- $Q_{\text{odd}}$ boundedness is parked as a negative/clarifying route:
  fixed-denominator fibers are exact `3x+q` numerator systems, not an easier
  ambient boundedness problem.
- `integer-supply-cross-domain-program.md` is the active way to keep the
  sparse overlay organized: use actual integer-supplied words as the outer
  filter, then score them across $\rho$/Haar mass, AB floor, Hercher local-minimum
  fields, endpoint return, reverse-tree supply, and modular context.  The
  current $(317,200)$ survey shows supplied words below the random fixed-row
  high-floor tail, with high weighted-loss and AB-prefix-deficit signatures.

Immediate artifact:

- keep `rho-dyadic-affine-cascade.md` as the compact recurrence overview;
- use `rho-fixed-row-cascade-analysis.md` for exact martingale tail
  comparisons, fixed-row moment DP, high-frontier effective-diffuseness probes,
  and row-conditioned follow-up;
- use `collatz.rho_cascade` for reproducible recurrence computations;
- leave integer admissibility as a future overlay: ask later whether the
  residue layer is provably equidistributed or independent enough over
  structured word classes;
- use `tools/supply_cross_domain_survey.py` and
  `tools/tailored_trace_reverse_probe.py` to maintain the current
  integer-supply dashboard and saved-terminal replay workflow;
- if the effective-diffuseness theorem is assumed true, the best application is
  not direct divisibility.  First test whether Hercher local-minimum affine
  inequalities improve when high-$R$ words must satisfy $E/m\ge 0.80$; if not,
  record the result as a structural $\rho$ theorem with limited cycle leverage.

## Parked Hercher-$\rho$ Integer-Admissibility Bridge

Core question: can the numerator structure learned from the $\rho$ cascade and
the local-ladder conjecture become useful after translating it into
Hercher / Simons integer-admissibility coordinates?

Current written source:

- `sequence-structure-survey.md`
- `qodd-boundedness-recurrence.md`
- `rho-dyadic-affine-cascade.md`
- `rho-local-ladder-proof-work.md`
- `hercher-local-minimum-affine-program.md`
- `knight-high-cycle-bridge.md`
- `rho-divisibility-tree-probe.md`

Current comparison lenses:

- local-minimum blocks: $m$, $(k_i,\ell_i)$, $L-m$, and repeated balanced
  block alphabets;
- rows and Diophantine supply: $(n,u)$, $D=2^n-3^u$, return quality, and which
  promising rows are realized by integer trajectories;
- cyclic floor and weighted profiles as diagnostics rather than a theorem-ready
  collapse criterion;
- integer divisibility, block congruences, and residue absorption where the
  rational class must be filtered back toward $\mathbb Z$;
- generalized `mx+d` and $Q_{\text{odd}}$ contrasts that show which structure
  persists after integer admissibility is relaxed.

Parked artifact:

- use `tools/profile_hercher_rho_bridge.py` and
  `tools/probe_hercher_rho_admissibility.py` as the first Hercher-$\rho$
  bridge experiments under the local-ladder working conjecture;
- decompose $\rho$ and $\rho_{\min}$ by rise/fall blocks and compare arbitrary
  fixed-row words, local-ladder/high-$\rho$ neighborhoods, and
  Hercher-admissible/integer-realized profiles;
- ask whether symbolic $\rho$ tails and extremal structure survive the
  integer-admissibility filters or are systematically suppressed.

Current read: row $(65,41)$ integer windows can still overlap the sampled
high-$\rho_{\min}$ block frontier, while the saved rows $(149,94)$, $(233,147)$,
and especially $(317,200)$ move downward.  The latest percentile probe suggests
that $m$ alone is not the suppressing coordinate; block-term concentration and
long-run placement are better suspects.  But the signals are weak and
search-family dependent.  This is no longer the active route unless a novel
metric or a negative/equidistribution theorem becomes the target.

Literature guardrail: Knight's 2026 high-cycle paper already identifies the
rational high-cycle parity vector with an upper Christoffel word and proves
those high cycles are not integer cycles.  The detailed local mapping is in
`knight-high-cycle-bridge.md`.  Treat this as confirming that the
balanced/high-$\rho$ layer is known structural territory.  The live question is
whether actual integer near-return windows show a measurable departure from the
fixed-row high-$\rho$ frontier after conditioning on local-minimum block data.

### Possible Hercher Analogue With Diffusion

The intended generalization is **not** to `3x+q` or broader `mx+q` maps.
Hercher's force comes from staying inside the positive-integer cycle regime and
using primitive local-minimum cycle word/block structure to derive
integer-admissibility restrictions by mechanisms independent of $\rho$.  The
analogous question for the current project is whether primitive word diffusion
supplies another integer-admissibility restriction:

```text
primitive word / local-minimum block structure
  + positive integer cycle constraints
  => required diffusion or forbidden concentration.
```

Equivalently, look for a contrapositive theorem:

```text
too much concentration in rise/fall block contributions
  => no positive integer cycle word.
```

The natural coordinates are Hercher-native, not rational-fiber-native:
local-minimum count $m$, rise/fall blocks $(k_i,\ell_i)$, reciprocal descent
loads, top-block contribution shares, inverse-Simpson effective block count
$E/m$, maximum run concentration, and positivity/order constraints at the
local minima.  A first experiment should filter to primitive rooted word
classes, apply increasingly Hercher-like necessary conditions, and ask whether
low diffusion is eliminated.  If yes, the theorem target is a Hercher-style
integer restriction.  If no, diffusion remains a structural $\rho$ statistic
with limited integer-cycle leverage.

Latest divisibility-tree read: `rho-divisibility-tree-probe.md` places
$\gcd(D,\rho)$ inside exact small-row $\rho_{\min}$ ascent graphs.  It finds no
nontrivial primitive exact hits through the checked rows and shows partial
absorption broadly distributed by rank/depth.  This supports the current split:
the $\rho$ ladder organizes numerator height, while divisibility still needs a
different residue mechanism.

Important clarification: this concerns cyclic closure $D\mid\rho$ in the
ordinary integer fiber.  It does not contradict the $Q_{\text{odd}}$ recurrence
fact that every finite word is realized by infinitely many integer numerators
inside every stable denominator fiber.  Finite parity-cylinder realization and
cyclic fixed-point integrality are different conditions.

## Cycle Obstructions And AB Minimax

Core question: use parity-word structure, cyclic $\rho$ sums, and denominator
arithmetic to rule out positive integer cycles.

Current written sources:

- `cycles.md`
- `rho-dyadic-affine-cascade.md`
- `rho-local-ladder-proof-work.md`
- `ab-minimax-proof.md`
- `ab-minimax-development-notes.md`
- `ab-minimax-cross-session-insights.md`
- `cycle-length-bound-proof.md`
- `cycle-length-bounds-reference.md`

Package and tool surface:

- `collatz.cycles`
- `collatz.cycle_bounds`
- `collatz.bridge_analysis`
- `tools/probe_cycle_obstructions.py`
- `tools/probe_generalized_cycle_rows.py`
- `tools/survey_integer_near_cycles.py`
- `tools/probe_weighted_drop_defects.py`
- `tools/probe_weighted_recovery_profiles.py`
- `tools/probe_weighted_survivor_classes.py`

Extraction direction:

- keep theorem statements and proof status in standalone docs;
- keep exact formulas and stable row computations in tested package code;
- treat notebooks as provenance and examples, not as the source of truth;
- use the shifted-$\rho$ dyadic cascade as numerator-side structure: its
  fixed-row pullback gives rooted $\rho$ extrema and swap monotonicity, while
  denominator-sensitive divisibility remains separate;
- track the local-ladder proof separately in `rho-local-ladder-proof-work.md`,
  but treat it as parked: a strong conjectural description of fixed-row cyclic
  $\rho_{\min}$ geometry whose proof should resume only after a clearer use
  appears;
- keep AB and the local-ladder conjecture as rational fixed-row extremal
  baselines while the active exploratory target shifts back to the shifted
  $\rho$ recurrence / Haar cascade itself.

Current empirical bridge:

- `near-neutral-trajectories.md` now records an integer near-return survey that
  starts from above-seed excursions and measures long windows which nearly close
  in endpoint distance;
- the first positive row-ladder examples fall well below the same-row AB floor,
  so they are useful lower-end witnesses, but the AB-facing pressure point is
  the largest AB-floor ratio among still-good positive near returns in each row;
- the first weighted-defect pilot around AB says coherent delayed-recovery
  clusters are costly, while centered range, raw defect count, and repeated
  sorted drop/recovery blocks are poor proxies for exact weighted loss;
- the next pilot measures AB-anchored rooted recovery times and prefix
  deficiency at the minimum-weight root, and it already compares those profiles
  against retained integer near-return survivor tables;
- a first survivor-class tractability probe says the current weighted-loss plus
  minimum-root early-mass filters do not rapidly collapse reachable survivors
  into an AB / upper-mechanical language: small exact rows already admit nearby
  non-AB tight survivors, and sampled AB-band survivors can stay far from the
  distinguished AB word;
- the conclusion is to park that collapse program unless a sharper
  integer-admissibility ingredient appears, not to keep widening the same filter
  panel;
- special near-neutral rows predict where candidates should be supplied. It is
  still open whether row arithmetic and bounds on the additive term can exclude
  classes of bad rows before search.

## Rational And Extended Cycle Space

Core question: understand accelerated Collatz dynamics over
$Q_{\text{odd}}$ and related rational extensions, especially eventual
periodicity, denominator persistence, and realized factors of
$2^n - 3^u$.

Current status:

- direct $Q_{\text{odd}}$ boundedness is parked as a negative/clarifying
  route: after the denominator's $3$-part is exhausted, each orbit lies in a
  fixed denominator fiber with numerator map `p -> p/2` or `(3p+q)/2`;
- use `qodd-boundedness-recurrence.md` as the reference reformulation: after the
  denominator transient, generalized `3x+q` fibers are exact numerator
  systems, not an easier rational relaxation;
- reuse this only as background for parity-cylinder, residual, and block
  recurrence formulas in the Hercher-$\rho$ bridge.

Notebook sources:

- `notebooks/rationals.ipynb`
- `notebooks/rationals{1-2}.ipynb`
- `notebooks/nb rho functions/rho_dyadic_word_recursion.ipynb`
- `notebooks/fractional multiplier.ipynb`
- `notebooks/fractional multiplier2.ipynb`
- `notebooks/nb cycles/reverse_noncyclic_rational.ipynb`

Open themes:

- distinguish elementary prime divisibility from denominator factors that
  survive in reduced rational cycles;
- preserve the dyadic word-recursion view of shifted $\rho$ coordinates as a
  generator/diagnostic, while keeping the denominator-normalized $\rho/D$
  cycle coordinate separate;
- track the broader bounded/eventually periodic orbit question for
  $Q_{\text{odd}}$ as a parked, harder-than-integer extension rather than the
  next active route.

## Generalized `mx+d` Near Misses

Core question: use generalized accelerated maps to find rare low-offset cycles
and structured near misses that may illuminate denominator obstructions in the
ordinary `3x+1` case.

Current written sources:

- `cyclic-matrix-lattice-program.md`
- `generalized-cycle-row-guided-hits.md`
- `3xq-cycle-fiber-map-primitive-small.md`

Current tool surface:

- `tools/map_3xq_cycle_fibers.py`
- `tools/search_generalized_cycle_hits.py`
- `tools/classify_generalized_cycles.py`
- `tools/probe_generalized_cycle_rows.py`
- `tools/probe_generalized_fiber_divisibility.py`
- `tools/compare_prefix_to_generalized_cycle.py`

Reviewed starting point:

- the first cross-multiplier row ranking singles out the `m=5`, `(n,u)=(7,3)`
  row because $5^3=2^7-3$ and several necklaces absorb its denominator;
- the scaled `m=5`, `(14,6)` row is the next factor-rich comparison row, while
  prime-denominator rows are useful controls.
- the least-offset fiber formula recovers known `3x-1` cycles as $q_0=1$
  controls, but the first exact rows show low-offset divisibility remains a
  sparse arithmetic overlay rather than a stable word-shape signal.
- the primitive `3x+q` map removes repeated traversals such as `1010=(10)^2`
  and `111=(1)^3`; up to `n=12`, primitive positive $q_0=1$ hits occur only
  at the expected `q=-1` lengths `1`, `3`, `11` and the ordinary `q=1`
  length `2`.

Research priority:

- build structured hit tables with random-residue baselines before drawing
  conclusions about apparent structure.

## Analytic Residue Bridge

Core question: connect real weighted-floor geometry for structured parity words
to the finite cyclic-numerator constraints modulo
$D=2^n-3^u$.

Current written source:

- `analytic-residue-bridge.md`
- `analytic-embedding-literature-map.md`

Practical first target:

- choose one structured high-floor word family, one prime-power factor
  $p^a\mid D$, and one residue-distribution statistic for
  $\rho_k(b)\pmod{p^a}$ before trying to package the real and finite sides in a
  broader adelic language.

Current status:

- the broad literature mine is parked for later;
- the active practical work is back on weighted drops and high-floor survivor
  structure in `near-neutral-trajectories.md`.

## Symbolic Cosets And Partition Layers

Core question: represent Collatz dynamics through affine cosets, symbolic
transforms, lambda layers, and partition/lattice views.

Notebook sources:

- `notebooks/nb symbolic cosets/*`
- `notebooks/nb partition layers/*`
- `notebooks/nb lattices/lattice_explore.ipynb`
- `notebooks/nb ab graphs and trees/*`

Extraction direction:

- split pure coset data models and symbolic transforms from notebook display
  and persistence helpers;
- convert stable symbolic formulas into small typed functions with regression
  tests.

Current mining note:

- `symbolic-power-coset-mining.md` records the useful subset of the symbolic
  power-coset notebooks: parity-cylinder expansion, generalized
  `T_{m,k}` iterate polynomials, small congruence-condition examples, and the
  limited Hercher-facing role of this machinery.

## Trees, Branches, And Parity Structure

Core question: understand reverse trees, branch behavior, parity images, parity
ratios, and binary sequence structure.

Notebook sources:

- `notebooks/nb trees/*`
- `notebooks/coll_extension.ipynb`
- `notebooks/branch_point_explore.ipynb`
- `notebooks/nb sequence parity/*`
- `notebooks/nb parity ratios/*`
- `notebooks/unique binary sequences.ipynb`

Current cleanup status:

- parity-ratio notebooks now have purpose/status headers;
- `parity_ratios1.ipynb`, `parity_ratios4.ipynb`, and `parity_ratios5.ipynb`
  are the retained active variants;
- `parity_ratios2.ipynb`, `parity_ratios3.ipynb`, and
  `rats_explore_ipad.ipynb` are archive candidates after checking for unique
  examples.

Extraction direction:

- move reusable sequence statistics and plotting scaffolding into package
  modules;
- keep generated image artifacts only when they are curated evidence.

## Torus-Based Exploration: ×2 And ×3 Dynamics

Core question: embed Collatz trajectories into the joint $\times 2, \times 3$
dynamics on the 2D torus $(\mathbb{R}/\mathbb{Z})^2$ via
$N \mapsto (\{\log_2 N\}, \{\log_3 N\})$ and use torus geometry:
Furstenberg-type rigidity, winding structure, and Fourier analysis on the torus
as possible ways to expose organization invisible in the scalar return-quality
picture.

Current written source:

- `torus-directions.md`

Key connections:

- near-return integer witnesses are the primary data for empirical torus plots;
- `5x+1` verified closed orbits are finite closed point sets on the analogous
  torus and are the first concrete objects for visual inspection;
- the continuous torus Fourier question is the real-analytic version of the
  discrete residue question in `analytic-residue-bridge.md`;
- the AB word's extremal status may have a torus interpretation as a
  low-discrepancy curve in the Weyl sense.

Status: not yet started; all work is prospective. The suggested first artifact
is a small notebook plotting torus paths for the top near-return witnesses
alongside a random baseline and the AB word at the same row.

## External Bounds And Reference Material

Core question: connect local cycle-obstruction work to the literature on
verified ranges, cycle-member lower bounds, and Hercher-style arguments.

Current written sources:

- `hercher.md`
- `hercher2.md`
- `sequence-structure-survey.md`

Open bridge question:

- the m-cycle literature gains force by staying in the positive-integer class;
  keep asking whether rational $Q_{\text{odd}}$ block extremals or negative
  controls reveal a statistic worth carrying back to a Hercher / Simons-style
  admissibility argument.

Reference handling:

- PDFs and extracted paper text should remain local unless explicitly approved
  for version control;
- durable summaries and comparisons belong in `docs/research/`.
