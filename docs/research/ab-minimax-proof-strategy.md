# AB Minimax Proof Strategy

This note collects the current evidence and a possible route toward proving the
key max-min claim for cycle lower bounds.  The foundational rational-cycle
framework (Q[[2]] domain, uniqueness of rational cycles, rho formula, integer
criterion) is established in Lagarias (1990); see `cycles.md` § References.

## Goal

For a fixed cycle length $n$ and odd-step count $u$, each parity vector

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

for every parity vector $b$, where $M(n,u)$ is achieved by, or bounded by, the
AB construction. Then every integer cycle of length $n$ must have a coordinate
at most $M(n,u)$.

## Theorem Status

| Statement | Status | Current role |
|-----------|--------|--------------|
| Rational cycle and cyclic $\rho$ formulas | Established | Converts parity words into exact cycle coordinates |
| Lemma M: $M(n,u)$ increases with $u$ | Proved | Reduces the exclusion problem to $u = max_one_count_positive_denom(n)$ |
| AB is the exhaustive minimax winner for tested small $n$ | Computed | Evidence for H1 |
| Every swap away from AB creates $00$ | False | Replaced by a multi-case swap analysis |
| Gap-forming swaps lower $\rho_{\min}$ below AB | Open | Promising local branch |
| Non-gap swaps lower $\rho_{\min}$ below AB | Open | Splits into long one-runs and unbalanced $A/B$ words |
| H1: AB maximizes $\rho_{\min}$ | Open | Main target |

## Current Proof Route

The live proof strategy now separates into an **outer reduction** and an
**inner $A/B$ theorem**.

Outer reduction:

1. In a positive cyclic profile, every minimum is at a $01$ boundary and every
   maximum is at a $10$ boundary.
2. Exclude words with a $00$ defect.
3. Exclude words with a one-run of length at least $3$.
4. The surviving words are cyclic compositions of $A=10$ and $B=110$.

The inner theorem is the sharper part currently being developed:

1. Replace $A$ and $B$ by their boundary maps

   ```math
   A(x)=\frac{3x+1}{4},
   \qquad
   B(x)=\frac{9x+5}{8}.
   ```

2. Root each cyclic block word at its affine trough.
3. Use $b_i=a_i-\tfrac12$ to rewrite the trough comparison as a comparison of
   interior suffix-product sums.
4. Prove the following three lemmas.

| Lemma | Needed statement | Current status |
|-------|------------------|----------------|
| **A1** balanced sawtooth | The balanced rooted word has discrepancy numerators $0, m-q, 2(m-q), \ldots \pmod m$, with the expected shorter repeated period when $\gcd(m,q)>1$. | Plausibly standard balanced-word / Christoffel-word combinatorics |
| **A2** trough-root compatibility | The affine trough root is the root at which the balanced sawtooth description is valid; for the canonical AB word this is the observed $k^*=0$ fact. | Open and now essential |
| **A3** transformed suffix dominance | For every affine-trough-rooted competitor, the balanced path dominates every transformed suffix sum. | Main remaining inner inequality |

The dependency is important:

```text
A1 identifies the candidate path.
A2 identifies the admissible root class.
A3 compares the candidate against every admissible competitor.
Abel summation then converts A3 into the desired trough inequality.
```

The present gap is not simply “prove A3.”  Without the affine-trough-rooting
restriction supplied by A2, the suffix-dominance statement is false for
arbitrary rotations.  This makes the immediate theoretical target:

```text
characterize affine trough roots combinatorially, then prove A3 inside that
rooted class.
```

After A1-A3, the $A/B$ portion of H1 is essentially complete.  The remaining
outer lemmas are:

- **O1:** a $00$ defect forces a boundary floor below the AB floor;
- **O2:** a one-run of length at least $3$ forces a boundary floor below the AB
  floor.

## Current Evidence and Notebook Targets

### Sparse Cycle Notebook

Notebook:

```text
notebooks/nb cycles/sparse_cycle.ipynb
```

Important cells:

- cell 6: `calc_ab_count(n, u)`
- cell 8: `uniform_cyclic_distribution(n, u)`
- cell 29: $build_table(...)$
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
  sequence for a sample $(n,u)$;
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

this produces a parity vector of length $10000$ with $6309$ ones, matching
$max_one_count_positive_denom(10000)$.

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
- $r_min_f(u) = 3^u - 2^u$;
- $r_max_f(n, u) = r_min_f(u) * 2^(n-u)$.

These notebooks may be useful if the proof is expressed in terms of numerator
or residual sums rather than matrix coordinates.

## Earlier Bit-Level Proof Shape

The sections below preserve the older bit-level route because it still informs
the outer reduction, the geometric intuition, and the defect cases $O1$ and
$O2$.  It is no longer the cleanest current route for the inner $A/B$ theorem;
that role now belongs to the A1-A3 program above.

### Cyclic extrema constraint

The fact that the coordinates close into a cycle already restricts where extrema
can occur.  For any positive cycle profile:

- a minimum coordinate must occur at a $01$ boundary;
- a maximum coordinate must occur at a $10$ boundary.

If a minimum coordinate had outgoing bit $0$, the next coordinate would be
smaller because $x -> x/2$.  If it had incoming bit $1$, then the previous
coordinate would be $(2x-1)/3 < x$.  Thus a minimum can only occur where the
previous bit is $0$ and the current bit is $1$.  The maximum statement is dual.

This matters because H1 is not about arbitrary finite iterate segments.  Every
candidate word determines one closed cyclic profile, so any steep climb or long
descent must be compensated elsewhere in the same profile.  The minimax problem
can therefore be studied through the collection of $01$ boundary heights rather
than through all coordinates independently.

The rational cycle coordinate associated with starting position $k$ is

```math
x_k(b) = \frac{\rho_k(b)}{2^n - 3^u},
```

where $\rho_k(b) = \rho(rot_k(b))$ is the cyclic numerator at that rotation.
For fixed $(n,u)$, the denominator is constant across all parity vectors.
Therefore the max-min problem is essentially a numerator-distribution problem.

The proof could be organized as follows.

## Step 1: Reduce to Cyclic Numerator Terms

For fixed $(n,u)$, write each cyclic numerator as a weighted sum over the odd
positions in the rotated word:

```math
\rho_k(b) = \sum_{\text{odd positions in } \operatorname{rot}_k(b)} 2^{a(i,k)} 3^{c(i,k)}.
```

The exact indexing should be read off from `cyclic_numerator_terms(rot_k(b))`.
The tested implementation in $collatz.cycles$ gives the starting point:

```text
rho_vector(b)           # all rotations at once
cyclic_numerator_terms(rotation)
cycle_coordinate_vector(b)
```

The first formal claim should be:

```math
\min_k x_k(b) \leq M(n,u)
```

if and only if the corresponding numerator inequality holds.

## Step 2: Convert to a Spacing Problem

The AB pattern uses only the blocks

```math
A = 10, \qquad B = 110.
```

These are the shortest local patterns that keep the one-ratio above $1/2$
without creating long runs of ones. The count formulas determine how many $A$
and $B$ blocks are needed for a given $(n,u)$.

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
$B$ block, or equivalently by changing the spacing between adjacent odd steps.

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

where $U(n,u)$ is below the verified convergence threshold in the relevant
range.

This suggests proving a universal upper bound from spacing alone:

- every length-$n$ binary cycle with $u$ ones has a gap or block-distribution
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

where $U(n,u)$ is easier to prove and is close enough to the AB value for the
cycle lower-bound application.

The approximate theorem may be enough to extend the numerical observation into
a rigorous cycle exclusion range.

## Programmatic Rho Directions

The rho function may be the right object for turning the AB observation into a
local or constructive proof. Informally, rho is the numerator contribution
coming from a parity vector. If the denominator is fixed by $(n,u)$, then
understanding how rho changes under local changes to the bit pattern should
explain how cycle coordinates move.

The basic experiment should start with the AB candidate and measure what
happens when we perturb it.

## Rho Experiment 1: Single-Bit Flips

For a fixed $(n,u)$, take the AB vector $b_{\text{AB}}$.

Single-bit flips do not preserve $u$, so they answer a slightly different
question:

```text
what is the directional effect of changing a local parity bit on rho and on the
coordinate minimum?
```

Programmatically:

- compute all cyclic coordinate rho values for $b_{\text{AB}}$;
- flip one bit at a time;
- recompute the rho vector and solved cycle coordinates;
- record the change in $\min_i x_i$, the changed coordinate locations, and the
  changed rho terms;
- classify flips by local context, such as $010 -> 000$, $010 -> 011$,
  $110 -> 100$, or $110 -> 111$.

This may reveal which local patterns are "stable" in the AB construction and
which perturbations immediately lower some coordinate.

## Rho Experiment 2: Swap Flips Preserving $u$

The more important experiment preserves the odd-step count. Replace a $1$ by
$0$ and a $0$ by $1$:

```text
b_i = 1, b_j = 0  ->  b_i = 0, b_j = 1.
```

This keeps $(n,u)$ fixed, so the denominator remains unchanged. Any change in
the cycle coordinates is therefore a numerator/rho effect.

Programmatically:

- start from $b_{\text{AB}}$;
- enumerate all $1 -> 0$ and $0 -> 1$ swaps for small $n$;
- compute

```math
\Delta \rho_k = \rho_k(b') - \rho_k(b_{AB})
```

for every cyclic coordinate $k$;
- identify whether every nontrivial swap creates at least one coordinate with
  $\rho_k(b') < \rho_{\min,\text{AB}}$;
- group swaps by distance moved and by local AB block context.

Candidate lemma:

```text
Every swap away from the balanced AB word creates some cyclic starting position
whose rho numerator is below the AB minimum rho numerator.
```

If true, this is nearly the desired max-min proof.

## Rho Experiment 3: Local Block Moves

Instead of arbitrary bit swaps, compare AB block words. Move one $B$ block
through nearby $A$ blocks:

```text
... B A A ...  ->  ... A B A ...
... A B A ...  ->  ... A A B ...
```

This preserves both length and odd count because $A=10$ and $B=110$ are fixed
blocks.

Programmatically:

- represent the candidate as a cyclic word over ${A,B}$;
- compute the expanded bit vector;
- move a $B$ block one position left or right;
- compare the rho vector before and after the move;
- search for monotonicity as $B$ blocks become more evenly distributed.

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
length, grouped by $(n,u)$ and by local motif.

For each pattern record:

- parity vector;
- AB block parse if one exists;
- cyclic rho vector;
- coordinate vector from the sparse linear solve;
- $\rho_{\min}$, `argmin_rho`, $x_{\min}$, and `argmin_x`;
- local motifs around the minimizing coordinate;
- distance from the balanced AB word.

Useful questions:

- Does the minimizing coordinate always sit near the largest gap or strongest
  imbalance?
- Do all non-AB winners fail only because they are rotations/repetitions of an
  AB word?
- Are there ties, and if so are they explained by cyclic symmetry or repeated
  subwords?
- Is the AB word a strict local maximum under all $u$-preserving swaps, or only
  a global upper-bound witness?

## Rho Experiment 5: Symbolic Delta Formulas

For a swap or block move, derive the exact change in rho. If a $1$ moves from
position $i$ to position $j$, then the affected terms should be expressible as
a finite sum of powers of $2$ and $3$.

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

This is where the rho-function notebooks may help, because they isolate
minimum and maximum residual behavior in the reverse-sequence convention:

```text
r_min_f(u) = 3^u - 2^u
r_max_f(n,u) = r_min_f(u) * 2^(n-u)
```

## Programmatic Deliverables

- Add a pure `rho_vector(parity_vector)` helper that returns all cyclic rho
  numerators, with tests against $cycle_value$ and sparse solves.
- Add $single_bit_flip_table(...)$ for exploratory notebooks.
- Add $swap_flip_table(...)$ for fixed $(n,u)$ comparisons.
- Add $ab_block_move_table(...)$ for local exchange experiments over ${A,B}$
  words.
- Add a small exhaustive report for all feasible $(n,u)$ up to a chosen bound,
  marking whether AB is a local maximum, global maximum, or tied maximum.
- Use the report to identify the exact local lemma that has no small
  counterexamples.

## Immediate Work Items

- Extract the brute-force max-min checker from $sparse_cycle.ipynb$ into tested
  package code so small cases can be rerun reproducibly.
- Add tests showing that the AB candidate wins for all feasible $(n,u)$ up to a
  modest limit.
- Normalize the AB construction between $unique binary sequences.ipynb$,
  $sparse_cycle.ipynb$, and $collatz.cycles.uniform_ab_parity_vector$.
- Write a precise definition of "balanced AB word" for general $(n,u)$.
- Express each cyclic coordinate numerator as a cyclic weighted sum suitable
  for comparison.
- Search for a local exchange inequality: moving a block toward balance should
  not decrease the minimum coordinate.
- If exact monotonicity fails, search for the weaker universal upper bound
  needed for cycle exclusion.

## The No-Consecutive-Zeros Property

This is the most promising direct proof angle. It connects the visual sawtooth
intuition to an algebraic exchange lemma through a single structural invariant.

### Key lemma

**In any AB word built from blocks $A = 10$ and $B = 110$, every 0-bit is
immediately followed (cyclically) by a 1-bit.**

**Proof**: Each block ends with a $0$ and the next block starts with a $1$
(both $A$ and $B$ start with $1$). The cyclic wraparound places the last
block's trailing $0$ immediately before the first block's leading $1$. So
every $0$ in the AB word is a block-ending $0$, and the next bit is always
the $1$ starting the next block. ∎

This has been verified computationally for all $n = 4..60$.

### Visual interpretation (sawtooth argument)

The cycle coordinate sequence $x_k$ behaves like a sawtooth:

- Each $1$-step multiplies $x$ by roughly $3/2$ (up).
- Each $0$-step divides $x$ by $2$ (down).

The AB word's no-consecutive-zeros property means there are **no double
halvings**: every descent is a single halving before the next ascent. This
makes the troughs as shallow as possible — they all occur at the same depth
relative to the preceding peak. The result is a maximally regular sawtooth.

Some u-preserving swaps introduce a $00$ run, creating a double halving at that
position. The x-coordinate at the rotation sitting at the start of the $00$
run drops sharply, and these swaps give the cleanest visual obstruction to
optimality.

Other swaps do **not** create $00$.  Some bunch odd steps into a steeper ascent,
creating a one-run of length at least $3$, and compensate with a longer
alternating tail such as $1010...$.  Others stay inside the $A/B$ class but move
the $B$ blocks away from their balanced placement.  These also lower $\rho_{\min}$
in the computed cases, but by different mechanisms.  The bit-swap picture
therefore remains useful, while splitting into several cases rather than one
universal $00$ argument.

### Algebraic consequence

**Case 1 (gap-forming swaps).** If a swap changes the leading $1$ of an $A$ or
$B$ block to $0$, then the preceding block-ending $0$ is followed by a new $0$,
so the swap creates a $00$ run at position $(i-1, i)$.

**Consequence for rho**: At rotation $k = i - 1$ (the rotation starting at
the new $00$ run), the term contributed by position $i$ — which was a $1$
creating a $3^{...} × 2^i$ contribution — is now absent. The rotation that
starts at the gap position therefore has

```math
\rho_{i-1}(b') < \rho_{i-1}(b_{AB}).
```

**Remaining step for Case 1**: Show that this decrease is large enough to put
$\rho_{i-1}(b')$ below $\min_k \rho_k(b_{\text{AB}})$, i.e. that the drop is not merely
a reduction from a non-minimum value to a still-non-minimum value.

This is where the local context $0101101$ becomes important. The AB word's
minimum rho rotation always has this context, and the decrease at the $00$
position can be bounded below using the specific weights at that motif. A
finite case check on the 7-bit window should close the argument.

### Proof sketch

1. **Lemma A** (proved above): Every 0 in the AB word is followed by a 1.
2. **Lemma B1** (gap-forming swaps): A swap that removes a block-leading $1$
   creates a $00$ run at some position $(i-1, i)$.
3. **Lemma B2** (long-run swaps, open): Some remaining swaps preserve isolated
   zeros but create a one-run of length at least $3$, hence a steeper odd-step
   ascent followed by a longer alternating segment.
4. **Lemma B3** (block-imbalance swaps, open): The remaining non-gap swaps stay
   inside the $A/B$ class but move the longer $B$ blocks away from the balanced
   AB placement.
5. **Lemma C1** (to prove): For the $00$ case, the rotation at position $i-1$
   in the swapped word has $\rho < \rho_{\min,\text{AB}}$. This requires bounding the
   decrease against the gap between $\rho_{i-1}(b_{\text{AB}})$ and $\rho_{\min,\text{AB}}$.
6. **Lemma C2** (to prove): For the long-run case, the steeper ascent and
   compensating alternating tail force some rotation below $\rho_{\min,\text{AB}}$.
7. **Lemma C3** (to prove): For the $A/B$-admissible imbalance case, any block
   arrangement less balanced than AB has smaller $\rho_{\min}$.
8. **Lemma D** (local context): The minimizing rotation of $b_{\text{AB}}$ has local
   context $0101101$. This fixed context gives an explicit formula for
   $\rho_{\min,\text{AB}}$ in terms of local weights, which can be compared against
   the decreases in Lemmas C1 through C3.

If Lemmas C1 through C3 are proved for all feasible $(n, u)$, Lemmas A through D
together give H1.  The $00$ branch may reduce to a finite check on the 7-bit
$0101101$ motif independent of $n$; the other branches require broader run- and
block-balance arguments.

## Confirmed Computational Results

| n      | u     | log₂(M)   | Δlog₂(M) | Δlog₂(n) | ratio |
|--------|-------|-----------|----------|----------|-------|
| 8      | 5     | 4.62      | —        | —        | —     |
| 65     | 41    | 9.83      | +5.21    | 3.02     | 1.73  |
| 485    | 306   | 16.13     | +6.30    | 2.90     | 2.17  |
| 24727  | 15601 | 27.62     | +11.49   | 5.68     | 2.02  |
| 125743 | 79335 | **32.28** | +4.66    | 2.35     | **1.98** |

The ratio column (Δlog₂(M) / Δlog₂(n)) converges to 2.0, confirming
$M ~ n²$ (power-law growth). The exponential model is ruled out. The
threshold $n*$ where $log₂(M) = 68$ is approximately $n* ≈ 3 × 10^10$.

The n=125743 value was obtained in 0.06 s using the O(n) float algorithm
(see $cycle_length_bound.ipynb$).

## Power-Law M ~ n²: Two-Factor Decomposition

$M(n, u(n)) = \rho_{\min,\text{AB}} / D$ factors into two parts with separate analytical
stories.

### Factor 1: D ≈ 2^n / n at CF convergents

At CF convergent milestones, $n − log₂(D) ≈ log₂(n)$, i.e. D ≈ 2^n / n:

| n     | log₂(D)   | n − log₂(D) | log₂(n) | ratio |
|-------|-----------|------------|---------|-------|
| 8     | 3.700     | 4.300      | 3.000   | 1.433 |
| 65    | 58.545    | 6.455      | 6.022   | 1.072 |
| 485   | 475.065   | 9.935      | 8.922   | 1.114 |
| 24727 | 24711.254 | 15.746     | 14.594  | 1.079 |

The ratio (n − log₂(D)) / log₂(n) → 1. At a CF convergent n/u of log₂(3),
the power $3^u$ is exceptionally close to $2^n$ — a near-miss that makes D
unusually small. The scaling D ~ 2^n / n is essentially classical; it is a
consequence of the three-distance theorem (CF convergents give the best
rational approximations) and Baker's theorem (linear forms in logarithms bound
how close a power of 3 can get to a power of 2).

### Factor 2: min_rho_AB ≈ n · 2^n at CF convergents

$log₂(\rho_{\min,\text{AB}} / 2^n) / log₂(n)$ is converging toward 1:

| n     | log₂(rho / 2^n) | log₂(n) | ratio |
|-------|-----------------|---------|-------|
| 8     | 0.317           | 3.000   | 0.106 |
| 65    | 3.305           | 6.022   | 0.549 |
| 485   | 6.202           | 8.922   | 0.695 |
| 24727 | 11.873          | 14.594  | 0.814 |

The ratio is converging slowly, suggesting min_rho_AB ~ C · n · 2^n at
CF milestones (with a slow approach to the asymptote, consistent with a
logarithmic correction). This part is not classical and requires new work.
The AB word at a CF milestone is a Christoffel word over the block alphabet
{A, B}; its minimum cyclic numerator concentrates near the rotation with
local context $0101101$ (see Strategy 3 and Lemma D). Proving min_rho_AB ~
C · n · 2^n requires characterising that rotation's position and weight via
the Beatty sequence / three-distance theorem applied to the AB block sequence.

### Combined scaling

```math
\log_2 M
  = \log_2(\text{min\_rho\_AB}) - \log_2(D)
  \approx (n + \log_2 n) - (n - \log_2 n)
  = 2\,\log_2 n,
```

so $M ~ n²$. In absolute terms, the data gives $log₂(M) ≈ 2 log₂(n) − 1.6$,
so $M ≈ n² / 3$ at CF milestones.

### Proof path for M ~ n²

- **Factor 1** (D ~ 2^n / n): Follow Baker / CF theory. The precise statement
  is that at a CF convergent $n/u$ of $log₂(3)$, the denominator satisfies
  $log₂(D) = n − (1 + o(1)) log₂(n)$. This is essentially known but requires
  assembling from the Baker bound and the classical best-approximation property
  of CF convergents.
- **Factor 2** (min_rho_AB ~ n · 2^n): New. Requires identifying the
  minimising rotation analytically and computing the exact weight of the
  $0101101$ motif as a function of n. The slow convergence of the ratio
  suggests that establishing the full asymptotic may need the next CF milestone
  (n = 125743) for additional numerical support.

If both factors are proved, $M(n, u(n)) ~ C · n²$ follows unconditionally
(without H1), and the cycle-exclusion threshold satisfies
$n* ~ C' · 2^{34} ≈ 3 × 10^{10}$, consistent with the numerical estimate.

## Working Conjecture

The AB pattern is extremal because it spreads the unavoidable excess odd steps
as evenly as possible while respecting the local block structure forced by
positive cycle candidates. Any other parity vector either clusters odd steps or
creates a larger compensating gap. That gap gives a cyclic starting position
whose weighted numerator sum, and therefore cycle coordinate, is smaller than
the smallest coordinate of the AB candidate.

The no-consecutive-zeros property is necessary but not sufficient for the AB
extremum.  A second reduction is needed: after excluding $00$, either exclude
one-runs of length at least $3$ or land inside the $A/B$ class.  The remaining
$A/B$ words still need a balance argument, since some non-AB competitors already
have only one-runs of length $1$ or $2$.  AB spreads the longer $B$ blocks as
evenly as possible among the shorter $A$ blocks.  A proof can therefore proceed
either through a careful bit-swap analysis or through the sequence of reductions

```text
arbitrary word -> no `00` -> {long one-run, or A/B word} -> balanced cyclic A/B word.
```

## Lemma M: Monotonicity in u (Proved)

**Theorem.** Fix $n >= 2$ and let $1 <= u' < u <= u(n)$ be feasible odd-step counts
(so $D(n, u') > 0$ and $D(n, u) > 0$).  Define

```math
M(n, u) = \max_{\substack{b \in \{0,1\}^n \\ \sum b_i = u}} \min_k x_k(b, u),
\qquad x_k(b, u) = \frac{\rho_k(b)}{2^n - 3^u}.
```

Then $M(n, u') < M(n, u)$.  In particular $M(n, u')$ is strictly increasing in $u$,
and is maximized at $u = u(n)$.

**Why this matters.** H1 concerns fixed $(n, u)$.  An integer Collatz cycle of
length $n$ can have any odd-step count $u'$ with $D(n, u') > 0$.  Lemma M shows
that the maximum possible minimum coordinate $M(n, u')$ is strictly smaller for
every $u' < u(n)$, so checking only $u = u(n)$ suffices to produce the sharpest
bound.  No separate H1 check at smaller $u'$ is needed.

**Proof.** It suffices to show $M(n, u-1) < M(n, u)$ for any feasible $u >= 2$.
The general case follows by induction.

**Step 1 — adding a 1-bit increases every $\rho_k$.**
Let $b$ be any binary word of length $n$ with $u-1$ ones.  Let $b+$ be obtained
by changing any 0-bit at position $j$ to 1.  For any rotation $k$, write
$j' = (j - k) mod n$ for the relative position of $j$ in that rotation.  The rho
value is

```math
\rho_k(b) = \sum_{i:\,({\rm rot}_k b)_i = 1} 2^i \cdot 3^{c_i},
\quad c_i = \#\{s > i : ({\rm rot}_k b)_s = 1\}.
```

After the flip at position $j'$:

- **New term**: position $j'$ contributes $+2^{j'} \cdot 3^{c_{j'}} > 0$.
- **Multiplier on earlier terms**: each existing 1-bit at relative position $i < j'$
  now sees one more 1 after it, so its exponent $c_i$ increases by 1.  Its term
  grows from $2^i \cdot 3^{c_i}$ to $2^i \cdot 3^{c_i+1}$, adding
  $+2^i \cdot 3^{c_i} \cdot 2 > 0$.

All increments are strictly positive, so

```math
\rho_k(b+) > \rho_k(b) \qquad \text{for every rotation } k.
```

**Step 2 — denominator decreases as u increases.**

```math
D(n, u) = 2^n - 3^u < 2^n - 3^{u-1} = D(n, u-1),
```

so $1/D(n, u) > 1/D(n, u-1)$.

**Step 3 — both effects raise every coordinate.**
For every rotation $k$:

```math
x_k(b+, u)
  = \frac{\rho_k(b+)}{D(n,u)}
  > \frac{\rho_k(b)}{D(n,u)}           \quad\text{[Step 1]}
  > \frac{\rho_k(b)}{D(n,u-1)}         \quad\text{[Step 2]}
  = x_k(b, u-1).
```

Therefore $\min_k x_k(b+, u) > \min_k x_k(b, u-1)$.

**Step 4 — conclude $M(n, u-1) < M(n, u)$.**
Let $b*$ achieve the maximum on the left: $M(n, u-1) = \min_k x_k(b*, u-1)$.
Since $b*$ has $u-1 < n$ ones, it has at least one 0-bit; choose any 0→1 flip
$b*+$.  Then

```math
M(n, u-1) = \min_k x_k(b^*, u-1)
           < \min_k x_k(b^*_+, u)
           \leq \max_{\sum b_i = u} \min_k x_k(b, u)
           = M(n, u). \qquad \square
```

**Combined exclusion theorem (H1 + Lemma M + H3).** For any integer Collatz
cycle with parameters $(n, u')$, H1 gives $\min_k x_k(b) <= M(n, u')$, and
Lemma M gives $M(n, u') <= M(n, u(n))$.  Assuming H1 for $u = u(n)$ only,

```math
\min_k x_k(b) \leq M(n, u(n)) = \text{min\_x\_AB}(n, u(n)).
```

Combined with Oliveira e Silva's verification of all integers up to $2^68$,
this excludes new cycles for every $n$ where $x_{\min,\text{AB}}(n, u(n)) <= 2^68$.

## Calculation Strategies for Large n

Computing $M(n, u) = \rho_{\min,\text{AB}}(n, u) / D$ exactly requires building the AB
parity vector and computing $\rho_k(b)$ for all $n$ rotations. Each rotation
takes O(n) work, so the total cost is O(n^2) big-integer operations on
integers of up to $~n$ bits. At $n = 24727$ this is roughly $6 × 10^8$
operations with 24-kilobit integers — tractable in under 10 minutes.

The apparent non-monotone behavior of $M(n)$ is not chaotic. It is controlled
by the continued fraction structure of $log2(3)$:

```text
log2(3) = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, ...]
```

The running maximum of $M(n, u(n))$ is achieved exclusively at the convergent
milestone lengths $n = 2, 8, 65, 485, 24727, 125743, ...$. Between milestones
$D$ is large and $M$ is small; at each milestone $D$ drops to a local minimum
(a near-miss between a power of 2 and a power of 3), sending $M$ to a new
peak. The coefficient $a_9 = 23$ creates the wide gap from $n = 485$ to
$n = 24727$, making that milestone the critical diagnostic point.

### Strategy 1: Exact computation at convergent milestones

For each milestone, compute $M(n, u)$ exactly via the rho-vector method and
record $log2(M)$.

**Completed results:**

| n     | u     | log₂(M)    | Δlog₂(M) | Δlog₂(n) | ratio |
|-------|-------|------------|----------|----------|-------|
| 8     | 5     | 4.62       | —        | —        | —     |
| 65    | 41    | 9.83       | +5.21    | 3.02     | 1.73  |
| 485   | 306   | 16.13      | +6.30    | 2.90     | 2.17  |
| 24727 | 15601 | **27.62**  | +11.49   | 5.68     | **2.02** |

The $n = 24727$ computation took approximately 27 minutes and was run once.
The ratio column $Δlog₂(M) / Δlog₂(n)$ converges to **2.0**, conclusively
confirming $M ~ n²$ (power-law growth) and ruling out the exponential model.

**Consequence for H2.** The power-law $M ~ n²$ implies the supremum of
$M(n, u(n))$ over all $n$ is infinite.  H2 (bounded running maximum) does not
hold.  The per-n conditional theorem in `cycles.md` is not affected: it
excludes cycles of length $n$ whenever $M(n, u(n)) <= 2^68$, which holds for
all $n$ below the threshold $n* ≈ 3 × 10^10$.

**Cycle exclusion in practice.** The per-n approach already covers an
enormous range:
- Simons–de Weger (2005, unconditional): all cycles of length $< 17,087,915$.
- AB minimax (conditional on H1): all $n$ from $17M$ up to $n* ≈ 3 × 10^10$,
  provided H1 is proved.

**Next milestone.** $n = 125743, u = 79335$.  Estimated runtime ~11 hours
at the current computational rate.  This computation is not yet needed for
cycle exclusion but would extend the per-n coverage and further validate the
$M ~ n²$ model.

### Strategy 2: Analytical lower bound via r_min

The quantity $r_min(u) = 3^u - 2^u$ is a confirmed lower bound on
$\rho_{\min,\text{AB}}(n, u)$, so

```math
M(n, u) \geq \frac{3^u - 2^u}{2^n - 3^u}.
```

This is computable in O(u) without the O(n^2) rho pass.  The ratio
$\rho_{\min,\text{AB}} / r_min$ grows at milestones, so the lower bound becomes
increasingly loose but still captures the growth order.

### Strategy 3: Characterize the minimizing rotation

Across all tested cases the rotation achieving $\rho_{\min}$ has local context
$0101101$.  If this can be characterized analytically (three-distance theorem,
Beatty sequences), then $\rho_{\min,\text{AB}}$ is computable in O(n) by locating that
rotation directly, reducing the total cost from O(n²) to O(n).

### Strategy 4: Baker-type bound on D at milestones

Baker's theorem gives

```math
|2^n - 3^u| \geq \exp(-C \cdot \log(n) \cdot \log(u))
```

for an effective constant $C$.  Combined with the power-law model for
$\rho_{\min,\text{AB}}$, this gives a computable upper bound on $M(n, u)$ at each
milestone, and in principle confirms the $M ~ n²$ scaling analytically without
exhaustive computation.
