# Research Thread Map

High-level map of the main research directions represented by the notebooks,
tools, and research notes. The detailed notebook-by-notebook triage remains in
`../notebook-theme-map.md`; this note records the durable themes that should
guide documentation and extraction work.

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
- `tools/probe_cycle_obstructions.py`
- `tools/probe_generalized_cycle_rows.py`

Extraction direction:

- keep theorem statements and proof status in standalone docs;
- keep exact formulas and stable row computations in tested package code;
- treat notebooks as provenance and examples, not as the source of truth.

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

Current tool surface:

- `tools/search_generalized_cycle_hits.py`
- `tools/classify_generalized_cycles.py`
- `tools/probe_generalized_cycle_rows.py`
- `tools/compare_prefix_to_generalized_cycle.py`

Research priority:

- build structured hit tables with random-residue baselines before drawing
  conclusions about apparent structure.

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

## External Bounds And Reference Material

Core question: connect local cycle-obstruction work to the literature on
verified ranges, cycle-member lower bounds, and Hercher-style arguments.

Current written sources:

- `hercher.md`
- `hercher2.md`
- `near-neutral-trajectories.md`

Reference handling:

- PDFs and extracted paper text should remain local unless explicitly approved
  for version control;
- durable summaries and comparisons belong in `docs/research/`.
