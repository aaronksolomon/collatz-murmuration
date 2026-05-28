# Notebook Theme Map

This is a working triage map for older exploratory notebooks. It is not a
mathematical source of truth; use it to decide which notebooks to annotate,
extract, archive, or leave as research artifacts.

## Diophantine and Rho Structures

- `notebooks/nb rho functions/r_func2.ipynb`: active source for reverse
  residual/rho sums and Diophantine solution families involving `2^n`, `3^u`,
  and parity-word residuals.
- `notebooks/nb rho functions/r_func_old.ipynb`: older version using a
  hand-written extended-gcd solver. Compare against `r_func2.ipynb`, then
  archive if no unique examples remain.
- `notebooks/nb gcd searching/neural_net_search.ipynb`: heavyweight
  TensorFlow experiment asking whether parity vectors predict large
  `gcd(tilde_rho(v), z)` values. Keep optional and outside default tests.
- `notebooks/nb rho functions/rho_dyadic_word_recursion.ipynb`: focused
  preservation of the old rational-notebook observation that the shifted
  coordinate $(2^{n+3} - \rho)/3^u$ has an exact two-branch dyadic recursion
  over leading-one binary word layers. Use it as a bridge to, not a replacement
  for, the modern $\rho/D$ cycle-coordinate plots.

## Rational and Extended Cycle Space

- `notebooks/rationals.ipynb`: large mixed notebook covering rational
  extension on odd-denominator rationals, cyclic matrix systems, rho/residual
  sums, searches for bounded/eventually periodic rational orbits, denominator
  factorization, and the small primality/Mersenne-prime probe near the end.
- `notebooks/rationals{1-2}.ipynb`: smaller snapshot of the same rational-cycle
  thread. Its dyadic shifted-rho recurrence has been extracted to
  `notebooks/nb rho functions/rho_dyadic_word_recursion.ipynb`; remaining
  rational-cycle material still needs comparison with `rationals.ipynb` before
  archive decisions.
- `notebooks/fractional multiplier.ipynb` and
  `notebooks/fractional multiplier2.ipynb`: rational odd-step multiplier
  experiments. Consolidate before further work.
- `notebooks/nb cycles/reverse_noncyclic_rational.ipynb`: already annotated;
  stable residual-sum convention is now represented in `collatz.cycles`.

Side interest: realized power-collision denominators. The raw divisibility
claim $p \mid 2^m - 3^u$ is elementary for odd primes $p \ne 3$ and is not
Collatz-specific. The Collatz-specific question is which such collisions are
realized by actual $Q_{\text{odd}}$ rational cycles, and which prime factors
survive cancellation as reduced denominators. The concrete notebook examples
are `7/8191`, whose cyclic portion has length `127` with `70` odd steps and
`8191 | 2^127 - 3^70`, and `7/1153`, whose cyclic portion has length `53` with
`26` odd steps and `1153 | 2^53 - 3^26`. This suggests both a forward search
for large prime-denominator witnesses from long rational cycles, and the
inverse problem: given an odd prime $p \ne 3$, find or bound a rational
$Q_{\text{odd}}$ orbit/cycle whose reduced eventual-cycle denominator is
divisible by $p$.

Global rational boundedness theme: several notebooks search around the stronger
claim that every $x \in Q_{\text{odd}}$ has a bounded/eventually periodic
iterate orbit. This is not the integer Collatz conjecture, and it may have more
linear-algebraic handles in the rational extension, but it is still a strong
global statement rather than a routine consequence of known cycle closure
experiments.

## Generalized `mx + k` and `ax + b` Maps

- `notebooks/generalized_explore2.ipynb`: survey of attractors and escaping
  behavior for odd `m`, odd `k` accelerated maps.
- `notebooks/why half half 1ratio.ipynb`: empirical parity one-ratio question
  for generalized affine maps.
- `notebooks/nb testing/genarilzed_coll_map.ipynb`: scratch tests for
  `general_coll_map`; convert useful checks to pytest and then archive.
- `notebooks/nb symbolic cosets/affine poly generation.ipynb`: focused symbolic
  generation of affine polynomials for generalized `T_{m,k}`.
- `notebooks/nb symbolic cosets/PCS poly cond explore.ipynb`: symbolic
  polynomial and Diophantine conditions for generalized coset iterates.
- `notebooks/nb symbolic cosets/matrix based poly cond solving.ipynb`: small
  matrix search for parameter conditions in generalized maps.

## Partition, Lambda-Layer, and Lattice Views

- `notebooks/nb partition layers/partition_cyc_explore.ipynb`: partition-space
  lambda-layer cycle exploration, including `Tau_1` / `Tau_2` notes and some
  arguments later marked as not working.
- `notebooks/nb partition layers/partition layers1.ipynb`: broad coset-layer
  expansion notebook with reusable-looking helper code.
- `notebooks/nb partition layers/partition layers2.ipynb` through
  `partition layers5.ipynb`: related layer expansion notebooks still needing
  individual headers and comparison.
- `notebooks/nb partition layers/partition layer iter check.ipynb`: small
  iteration check for layer/coset tables.
- `notebooks/nb lattices/lattice_explore.ipynb`: lattice visualization of
  trajectories against powers-of-three/lambda-layer coordinates.
- `notebooks/nb ab graphs and trees/abgraph_explore.ipynb` and
  `abtree_explore.ipynb`: AB graph/tree construction around partition/coset
  dynamics.

## Symbolic Cosets and Ordering Patterns

- `notebooks/nb symbolic cosets/PCS affine ordering.ipynb`: symbolic affine
  ordering and Latin-square-like index patterns.
- `notebooks/nb symbolic cosets/symbolic transforms.ipynb`: older symbolic
  transform exploration retained for provenance.
- `notebooks/nb symbolic cosets/symbolic fixed cylinder conditions.ipynb`:
  extracted replacement for the unique fixed-position parity-cylinder material
  from the retired iPad-era symbolic transform notebook.
- `notebooks/nb symbolic cosets/symbolic iterate expressions.ipynb`: symbolic
  iterate-expression notes including generalized-map references.
- `notebooks/nb symbolic cosets/cycles from symbolic.ipynb`: already annotated
  as a bridge from symbolic cosets to cycle conditions, denominator gaps, gcd
  search, and factorization.

## Tree, Branch, and Parity-Structure Views

- `notebooks/coll_extension.ipynb`: reverse-tree extension and parity-ratio
  search; useful because it records where a greedy rule fails.
- `notebooks/branch_point_explore.ipynb`: small branch-point power-of-two
  probe.
- `notebooks/nb trees/colltree_explore.ipynb`,
  `generic_mk_tree.ipynb`, and `tree_explore_older.ipynb`: tree construction
  notebooks needing a separate pass.
- `notebooks/nb sequence parity/*`: parity image and sequence-statistics
  notebooks needing group comparison for duplicate experiments.
- `notebooks/nb parity ratios/parity_ratios1.ipynb`: broad
  `rats20x400.npy` / `parity20x400.npy` parity-ratio distribution notebook.
  Status: `active-review` / `review-for-extraction`; keep as the primary
  large parity-ratio source until reusable helpers and conclusions are
  extracted.
- `notebooks/nb parity ratios/parity_ratios2.ipynb`: baseline
  `rats20x20.npy` parity-ratio notebook. Status: `archive-candidate`;
  superseded by `parity_ratios4.ipynb` after checking for unique examples.
- `notebooks/nb parity ratios/parity_ratios3.ipynb`: shorter
  `rats20x400.npy` follow-up with segment selection, weighted averages, and
  threshold spacing. Status: `archive-candidate`; mostly duplicates
  `parity_ratios1.ipynb`.
- `notebooks/nb parity ratios/parity_ratios4.ipynb`: precision-adjusted
  `rats20x20.npy` variant using `gmpy2` logarithms. Status: `active-review`;
  resolve whether the precision change is materially useful.
- `notebooks/nb parity ratios/parity_ratios5.ipynb`: negative-data
  `rats20x20negs.npy` variant. Status: `active-review`; keep until positive
  and negative examples are compared.
- `notebooks/nb parity ratios/rats_explore_ipad.ipynb`: small iPad-era
  `rats20x20.npy` scratch notebook. Status: `archive-candidate`; compare for
  unique examples before archiving. Several notebooks in this group load
  `data/*.npy` paths relative to a `notebooks/` kernel working directory; keep
  that assumption in mind before moving or executing them.
  The preserved local artifact
  `notebooks/data_images/parity_3x1_regular_neighborhood_6000x1000.png` is a
  `6000 x 1000` grayscale parity image generated by
  `notebooks/nb sequence parity/sequence_parity1.ipynb` cell `11`: the ordinary
  `3x+1` map around
  `x = 89159193430934285044835947`, with `spread=6000` and `depth=1000`.
  The center column starts with the parity word `11010` repeated nine times,
  then eventually reaches the stable `{1,2}` orbit (`2` at step `618`, `1` at
  step `619`).
  A regenerated candidate matches the saved image pixel-for-pixel. The nearby
  `5x+1` call has the same dimensions but a more random-looking image and does
  not match. The old `temp_image.*` names were renamed so future temporary
  notebook runs do not overwrite this artifact.
- `notebooks/unique binary sequences.ipynb`: binary necklace/permutation
  experiments that may overlap with current `collatz.cycles` helpers.

## Current Cleanup Position

Headers were added to the most relevant notebooks in the Diophantine/rho,
rational/extended-cycle, generalized-map, partition/lattice, symbolic-coset,
neural-gcd, and parity-ratio groups. The next cleanup pass should annotate the
remaining partition-layer, sequence-parity, tree, and older symbolic transform
notebooks before any move/archive/delete decisions.
