# AB Minimax Proof Strategy

This note collects the current evidence and a possible route toward proving the
key max-min claim for cycle lower bounds.

## Goal

For a fixed cycle length `n` and odd-step count `u`, each parity vector

```math
b \in \{0,1\}^n, \qquad \sum_i b_i = u,
```

determines a rational cycle solution

```math
x(b) = (x_1(b), \ldots, x_n(b)).
```

The computational claim is that a structured AB parity pattern gives the
largest possible minimum coordinate:

```math
\min_i x_i(b_{AB}) = \max_b \min_i x_i(b).
```

For the cycle lower-bound argument, equality is stronger than necessary. It is
enough to prove an upper bound:

```math
\min_i x_i(b) \leq M(n,u)
```

for every parity vector `b`, where `M(n,u)` is achieved by, or bounded by, the
AB construction. Then every integer cycle of length `n` must have a coordinate
at most `M(n,u)`.

## Current Evidence and Notebook Targets

### Sparse Cycle Notebook

Notebook:

```text
notebooks/nb cycles/sparse_cycle.ipynb
```

Important cells:

- cell 6: `calc_ab_count(n, u)`
- cell 8: `uniform_cyclic_distribution(n, u)`
- cell 29: `build_table(...)`
- cell 35: brute-force max-min check

This is the main working notebook. It constructs the AB candidate, solves the
cyclic sparse system, records the smallest coordinate, and checks small cases by
enumerating canonical parity vectors.

The most important observation is in the brute-force check: for the tested
small case, the sequence with the largest minimum coordinate agrees with the
uniform AB sequence.

### Unique Binary Sequences Notebook

Notebook:

```text
notebooks/unique binary sequences.ipynb
```

Important cells:

- cell 4: enumerates unique sequences and records the smallest canonical
  sequence for a sample `(n,u)`;
- cell 7: early `generate_min_sequence(n, u)` attempt;
- cell 8: AB count spreadsheet;
- cell 9: explicit length-10000 AB word construction.

Cell 9 is especially useful because it gives a constructive large example:

```text
BBBA*76 + ((BBBA*4) + A)*199 + BABA
```

After replacing

```text
A = 10, \qquad B = 110,
```

this produces a parity vector of length `10000` with `6309` ones, matching
`calc_u(10000)`.

This notebook may contain the seed of the general constructive AB recipe.

### Matrix Cycle Exploration Notebook

Notebook:

```text
notebooks/nb cycles/matrix_cycle_explore.ipynb
```

Important cells:

- cells 18-22: enumeration and ordering of canonical sequence solutions;
- cell 32: symbolic denominator terms;
- cells 38-40: Stirling/binomial bounds and transition-point search.

This notebook is useful for bounding the denominator and understanding how the
cyclic solution changes across parity vectors. It is not yet the max-min proof,
but it may provide inequalities needed to control the denominator/numerator
scale.

### Rho Function Notebooks

Notebooks:

```text
notebooks/nb rho functions/r_func2.ipynb
notebooks/nb rho functions/r_func_old.ipynb
```

Important cells:

- `r_sum(...)`;
- `r_min_f(u) = 3^u - 2^u`;
- `r_max_f(n, u) = r_min_f(u) * 2^(n-u)`.

These notebooks may be useful if the proof is expressed in terms of numerator
or residual sums rather than matrix coordinates.

## Possible Proof Shape

The rational cycle coordinate associated with a starting position is

```math
x_j(b) = \frac{r_j(b)}{2^n - 3^u},
```

up to the relevant sign convention and cyclic rotation. For fixed `(n,u)`, the
denominator is constant across all parity vectors. Therefore the max-min
problem is essentially a numerator-distribution problem.

The proof could be organized as follows.

## Step 1: Reduce to Cyclic Numerator Terms

For fixed `(n,u)`, write each coordinate numerator as a weighted cyclic sum of
the odd positions:

```math
r_j(b) = \sum_{\text{odd positions}} 2^{a(i,j)} 3^{c(i,j)}.
```

The exact indexing needs to be fixed once and used consistently. The tested
implementation in `collatz.cycles` gives the starting point:

```text
cyclic_numerator_terms(...)
cycle_value(...)
```

The first formal claim should be:

```math
\min_i x_i(b) \leq M(n,u)
```

if and only if the corresponding numerator inequality holds.

## Step 2: Convert to a Spacing Problem

The AB pattern uses only the blocks

```math
A = 10, \qquad B = 110.
```

These are the shortest local patterns that keep the one-ratio above `1/2`
without creating long runs of ones. The count formulas determine how many `A`
and `B` blocks are needed for a given `(n,u)`.

The structural conjecture is:

```text
among all parity vectors with length n and u ones,
the AB construction distributes odd steps as evenly as possible in the cyclic
order relevant to the weighted numerator sums.
```

This suggests a balanced-word or mechanical-word proof. The AB sequence should
be characterized as a cyclic balanced word over block types, not just as an
algorithm.

## Step 3: Prove Any Imbalance Lowers Some Coordinate

The key local move should compare two parity vectors that differ by moving a
`B` block, or equivalently by changing the spacing between adjacent odd steps.

Target lemma:

```text
If a parity vector has a larger spacing imbalance than the AB-balanced vector,
then some cyclic coordinate numerator is smaller than the AB minimum numerator.
```

This is the constructive crux. It would show that non-AB combinations cannot
beat the AB candidate because every extra clustering of odd steps creates a
compensating gap, and the coordinate anchored near that gap has a smaller
weighted numerator.

The proof does not need to rank every coordinate of every sequence. It only
needs to find one coordinate whose value is bounded above by the AB minimum.

## Step 4: Establish a Global Upper Bound

A full equality proof may be difficult. The lower-bound application only needs:

```math
\forall b,\quad \min_i x_i(b) \leq M_{AB}(n,u),
```

or even a slightly weaker explicit bound

```math
\forall b,\quad \min_i x_i(b) \leq U(n,u),
```

where `U(n,u)` is below the verified convergence threshold in the relevant
range.

This suggests proving a universal upper bound from spacing alone:

- every length-`n` binary cycle with `u` ones has a gap or block-distribution
  defect of at least a certain size;
- that defect forces one numerator sum below a computable value;
- the AB pattern realizes the extremal or near-extremal value.

## Step 5: Separate Exact and Approximate Claims

There may be two useful theorem levels:

Exact theorem:

```math
\min_i x_i(b) \leq \min_i x_i(b_{AB}).
```

Approximate theorem:

```math
\min_i x_i(b) \leq U(n,u),
```

where `U(n,u)` is easier to prove and is close enough to the AB value for the
cycle lower-bound application.

The approximate theorem may be enough to extend the numerical observation into
a rigorous cycle exclusion range.

## Programmatic Rho Directions

The rho function may be the right object for turning the AB observation into a
local or constructive proof. Informally, rho is the numerator contribution
coming from a parity vector. If the denominator is fixed by `(n,u)`, then
understanding how rho changes under local changes to the bit pattern should
explain how cycle coordinates move.

The basic experiment should start with the AB candidate and measure what
happens when we perturb it.

## Rho Experiment 1: Single-Bit Flips

For a fixed `(n,u)`, take the AB vector `b_AB`.

Single-bit flips do not preserve `u`, so they answer a slightly different
question:

```text
what is the directional effect of changing a local parity bit on rho and on the
coordinate minimum?
```

Programmatically:

- compute all cyclic coordinate rho values for `b_AB`;
- flip one bit at a time;
- recompute the rho vector and solved cycle coordinates;
- record the change in `min_i x_i`, the changed coordinate locations, and the
  changed rho terms;
- classify flips by local context, such as `010 -> 000`, `010 -> 011`,
  `110 -> 100`, or `110 -> 111`.

This may reveal which local patterns are "stable" in the AB construction and
which perturbations immediately lower some coordinate.

## Rho Experiment 2: Swap Flips Preserving `u`

The more important experiment preserves the odd-step count. Replace a `1` by
`0` and a `0` by `1`:

```text
b_i = 1, b_j = 0  ->  b_i = 0, b_j = 1.
```

This keeps `(n,u)` fixed, so the denominator remains unchanged. Any change in
the cycle coordinates is therefore a numerator/rho effect.

Programmatically:

- start from `b_AB`;
- enumerate all `1 -> 0` and `0 -> 1` swaps for small `n`;
- compute

```math
\Delta \rho_k = \rho_k(b') - \rho_k(b_{AB})
```

for every cyclic coordinate `k`;
- identify whether every nontrivial swap creates at least one coordinate with
  `rho_k(b') < min_rho_AB`;
- group swaps by distance moved and by local AB block context.

Candidate lemma:

```text
Every swap away from the balanced AB word creates some cyclic starting position
whose rho numerator is below the AB minimum rho numerator.
```

If true, this is nearly the desired max-min proof.

## Rho Experiment 3: Local Block Moves

Instead of arbitrary bit swaps, compare AB block words. Move one `B` block
through nearby `A` blocks:

```text
... B A A ...  ->  ... A B A ...
... A B A ...  ->  ... A A B ...
```

This preserves both length and odd count because `A=10` and `B=110` are fixed
blocks.

Programmatically:

- represent the candidate as a cyclic word over `{A,B}`;
- compute the expanded bit vector;
- move a `B` block one position left or right;
- compare the rho vector before and after the move;
- search for monotonicity as `B` blocks become more evenly distributed.

This is likely cleaner than raw bit flips because it respects the AB model.

Candidate local exchange lemma:

```text
If two adjacent gaps between B blocks differ by more than one, moving a B from
the smaller gap toward the larger gap cannot decrease the minimum rho value.
```

Equivalently, an imbalance-reducing exchange should move the sequence toward
the AB-balanced word while weakly improving the minimum coordinate.

## Rho Experiment 4: Small Pattern Catalogue

Small patterns should be studied exhaustively before trying to prove the global
statement. Build a catalogue for all cyclic binary patterns up to a modest
length, grouped by `(n,u)` and by local motif.

For each pattern record:

- parity vector;
- AB block parse if one exists;
- cyclic rho vector;
- coordinate vector from the sparse linear solve;
- `min_rho`, `argmin_rho`, `min_x`, and `argmin_x`;
- local motifs around the minimizing coordinate;
- distance from the balanced AB word.

Useful questions:

- Does the minimizing coordinate always sit near the largest gap or strongest
  imbalance?
- Do all non-AB winners fail only because they are rotations/repetitions of an
  AB word?
- Are there ties, and if so are they explained by cyclic symmetry or repeated
  subwords?
- Is the AB word a strict local maximum under all `u`-preserving swaps, or only
  a global upper-bound witness?

## Rho Experiment 5: Symbolic Delta Formulas

For a swap or block move, derive the exact change in rho. If a `1` moves from
position `i` to position `j`, then the affected terms should be expressible as
a finite sum of powers of `2` and `3`.

Target calculation:

```math
\Delta \rho_k =
\sum_{\ell \in S(k,i,j)} \pm 2^{a_\ell}3^{c_\ell}.
```

The goal is to factor this into a sign-controlled expression. A useful outcome
would be an inequality such as:

```text
moving an odd step from an overfull region into an underfull region increases
the smallest affected rho value, while the reverse move decreases some rho
value.
```

This is where the older rho notebooks may help, because they already isolate
minimum and maximum residual behavior:

```text
r_min_f(u) = 3^u - 2^u
r_max_f(n,u) = r_min_f(u) * 2^(n-u)
```

## Programmatic Deliverables

- Add a pure `rho_vector(parity_vector)` helper that returns all cyclic rho
  numerators, with tests against `cycle_value` and sparse solves.
- Add `single_bit_flip_table(...)` for exploratory notebooks.
- Add `swap_flip_table(...)` for fixed `(n,u)` comparisons.
- Add `ab_block_move_table(...)` for local exchange experiments over `{A,B}`
  words.
- Add a small exhaustive report for all feasible `(n,u)` up to a chosen bound,
  marking whether AB is a local maximum, global maximum, or tied maximum.
- Use the report to identify the exact local lemma that has no small
  counterexamples.

## Immediate Work Items

- Extract the brute-force max-min checker from `sparse_cycle.ipynb` into tested
  package code so small cases can be rerun reproducibly.
- Add tests showing that the AB candidate wins for all feasible `(n,u)` up to a
  modest limit.
- Normalize the AB construction between `unique binary sequences.ipynb`,
  `sparse_cycle.ipynb`, and `collatz.cycles.uniform_ab_parity_vector`.
- Write a precise definition of "balanced AB word" for general `(n,u)`.
- Express each cyclic coordinate numerator as a cyclic weighted sum suitable
  for comparison.
- Search for a local exchange inequality: moving a block toward balance should
  not decrease the minimum coordinate.
- If exact monotonicity fails, search for the weaker universal upper bound
  needed for cycle exclusion.

## Working Conjecture

The AB pattern is extremal because it spreads the unavoidable excess odd steps
as evenly as possible while respecting the local block structure forced by
positive cycle candidates. Any other parity vector either clusters odd steps or
creates a larger compensating gap. That gap gives a cyclic starting position
whose weighted numerator sum, and therefore cycle coordinate, is smaller than
the smallest coordinate of the AB candidate.
