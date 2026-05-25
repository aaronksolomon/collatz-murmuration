# Research Thread Map

High-level map of the main research directions represented by the notebooks,
tools, and research notes. The detailed notebook-by-notebook triage remains in
`../notebook-theme-map.md`; this note records the durable themes that should
guide documentation and extraction work.

## Active Sequence Structure Survey

Core question: after the first AB weighted-survivor collapse test failed, which
coordinates actually reveal compression, rigidity, or recurrence across integer
trajectory windows, rational $Q_{\text{odd}}$ cycles, and generalized
near-miss families?

Current written source:

- `sequence-structure-survey.md`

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

Immediate artifact:

- build one labeled cross-family panel before starting another narrow frontier
  search.

## Cycle Obstructions And AB Minimax

Core question: use parity-word structure, cyclic $\rho$ sums, and denominator
arithmetic to rule out positive integer cycles.

Current written sources:

- `cycles.md`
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
- keep AB as a rational fixed-row extremal baseline while the active
  exploratory target broadens beyond AB survivor collapse.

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

Notebook sources:

- `notebooks/rationals.ipynb`
- `notebooks/rationals{1-2}.ipynb`
- `notebooks/fractional multiplier.ipynb`
- `notebooks/fractional multiplier2.ipynb`
- `notebooks/nb cycles/reverse_noncyclic_rational.ipynb`

Open themes:

- distinguish elementary prime divisibility from denominator factors that
  survive in reduced rational cycles;
- track the broader bounded/eventually periodic orbit question for
  $Q_{\text{odd}}$ separately from integer-cycle exclusion.

## Generalized `mx+d` Near Misses

Core question: use generalized accelerated maps to find rare low-offset cycles
and structured near misses that may illuminate denominator obstructions in the
ordinary `3x+1` case.

Current written sources:

- `cyclic-matrix-lattice-program.md`
- `generalized-cycle-row-guided-hits.md`

Current tool surface:

- `tools/search_generalized_cycle_hits.py`
- `tools/classify_generalized_cycles.py`
- `tools/probe_generalized_cycle_rows.py`
- `tools/compare_prefix_to_generalized_cycle.py`

Reviewed starting point:

- the first cross-multiplier row ranking singles out the `m=5`, `(n,u)=(7,3)`
  row because $5^3=2^7-3$ and several necklaces absorb its denominator;
- the scaled `m=5`, `(14,6)` row is the next factor-rich comparison row, while
  prime-denominator rows are useful controls.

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
