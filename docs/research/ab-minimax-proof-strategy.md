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
