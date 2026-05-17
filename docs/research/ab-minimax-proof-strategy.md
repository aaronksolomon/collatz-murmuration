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
`max_one_count_positive_denom(10000)`.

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

## Computational Evidence

The current evidence is strong computational evidence, not a proof.

- `ab_minimax_explore.ipynb` exhaustively checks the positive-denominator rows
  through $n=14$. In every checked row from $n=4$ to $n=14$, the AB candidate is
  the unique minimax winner.
- For $n=15$, $u=9$, every distinct necklace reachable from the AB candidate by
  one fixed-$u$ bit swap has smaller $\rho_{\min}$.
- Across tested AB cases, the minimizing rotation has local context `0101101`,
  while the maximizing rotation has local context `0110101`.
- Inside sampled $A/B$ block families with at most eight $A$ blocks and eight
  $B$ blocks, the same balanced word maximizes the floor, minimizes the ceiling,
  and minimizes total boundary spread.

## Why AB Is Extremal

The conjecture is easiest to motivate geometrically. At fixed $(n,u)$, every
word uses the same total numbers of upward and downward steps, and every valid
coordinate profile must close back on itself after one circuit. A steep local
rise must therefore be paid for by a compensating fall somewhere else in the
same profile.

The minima are not free to occur anywhere: in a positive cycle they occur at
$01$ boundaries, while maxima occur at $10$ boundaries. The minimax problem is
therefore about keeping all candidate troughs high around a closed loop. Long
one-runs and long zero-runs visibly widen the oscillation. The AB construction
does the opposite: it avoids the coarse local defects and distributes the
stronger $B$ excursions as evenly as the density allows.

The working intuition is that any departure from that balance leaves at least
one $01$ boundary under-supported, so one trough drops below the AB floor. AB is
expected to win not because one local motif is magic by itself, but because
fixed counts plus cyclic closure turn uneven ordering into a wider oscillation:
some crest is pushed higher and some trough is forced lower.

The opposite endpoint of a row is also explicit. The clumped necklace
$1^u0^{n-u}$ realizes the absolute floor

```math
\rho_{\mathrm{abs\,min}}(u)=3^u-2^u.
```

The AB conjecture concerns the other endpoint: the balanced arrangement appears
to realize the largest possible row minimum.

## Analytic Core of the Current Route

The alternating word

```text
AAAA... = 1010...
```

is a repeated traversal of the known $\{1,2\}$ cycle. Replacing one $A=10$ by
one $B=110$ adds one odd step while keeping the zero count fixed, so the AB
construction can be read as the minimal-disturbance way to distribute the
required extra odd steps around the alternating baseline.

For rooted block words, the two boundary maps are

```math
A(x)=\frac{3x+1}{4},
\qquad
B(x)=\frac{9x+5}{8}.
```

Both satisfy $b_i=a_i-\tfrac12$. If

```math
P_i=\prod_{j\ge i}a_j,
```

then the affine numerator obeys

```math
\sum_i b_iP_{i+1}
  =
P_0+\frac12\sum_{i=1}^{m-1}P_i-\frac12P_m.
```

At fixed block counts, $P_0$ and $P_m$ are constant, so maximizing the rooted
trough is equivalent to maximizing the interior suffix-product sum. Writing

```math
P_i
  =
\left(\frac34\right)^{m-i}
\left(\frac32\right)^{B_{\mathrm{suffix}}(i)}
```

connects the objective directly to the rooted cumulative $B$-count path.

A hoped-for pointwise prefix comparison fails. The stronger evidence is instead
weighted: after writing

```math
B_{\mathrm{suffix}}(i)
  =
\frac{q(m-i)}{m}-d_i,
```

the suffix products become

```math
P_i
  =
\left(\frac34\right)^{m-i}
\left(\frac32\right)^{q(m-i)/m}
\left(\frac32\right)^{-d_i}.
```

The balanced path has the rigid arithmetic sawtooth

```text
0, m-q, 2(m-q), ... mod m,
```

with a shorter repeated period when $\gcd(m,q)>1$. Distinct rooted words can
have the same discrepancy multiset but different trough values, so plain
Schur-convexity is not enough; the order of the excursions matters.

Write

```math
P_i=w_ig_i,
\qquad
w_i=\alpha^{m-i},
\qquad
\alpha=\left(\frac34\right)\left(\frac32\right)^{q/m},
\qquad
g_i=\left(\frac32\right)^{-d_i}.
```

In the positive-denominator $A/B$ regime, $\alpha<1$, so $w_i$ increases with
$i$. For

```math
h_i=g_i^{\mathrm{bal}}-g_i^{\mathrm{comp}},
```

Abel summation gives

```math
\sum_i w_i h_i
  =
w_1\sum_i h_i
  +
\sum_{k=2}^{m-1}(w_k-w_{k-1})\sum_{i=k}^{m-1}h_i.
```

Thus it is enough to prove transformed suffix dominance:

```math
\sum_{i=k}^{m-1}
\left(\frac32\right)^{-d_i^{\mathrm{bal}}}
\ge
\sum_{i=k}^{m-1}
\left(\frac32\right)^{-d_i^{\mathrm{comp}}}
\qquad\text{for every }k.
```

No sampled counterexample has appeared in the checked $\alpha<1$ families. This
is the cleanest current analytic core for the inner $A/B$ theorem.

### Integer-walk reading of A3

Although the cycle coordinates are rational, the rooted discrepancy path is an
integer walk after clearing denominators. If $C_i$ is the prefix count of $B$
blocks, define

```math
N_i=mC_i-qi.
```

Then $N_0=N_m=0$, with steps

```text
B: +(m-q),
A: -q.
```

The rational discrepancy is $d_i=N_i/m$. Hence $A3$ is a statement about a
two-step integer walk followed by the transform
$N\mapsto(3/2)^{-N/m}$.

The rooting condition is essential. Compared at arbitrary roots, the suffix
dominance statement is false. It is only observed after each word is rooted at
its affine trough. Most sampled trough-rooted walks satisfy $N_i\ge0$, but a
small dense residual class has negative excursions. This is why $A2$ is a real
prerequisite for a clean proof of $A3$, not merely a normalization detail.

## Programmatic Experiments Still on the Critical Path

### Swap flips preserving $u$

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

### Local block moves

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

## Relation to the Bounding Problem

The monotonicity lemma, convergent-milestone computations, and candidate
cycle-length threshold now live in `cycle-length-bounds.md`.  They matter for
the eventual application of H1, but they are logically downstream from the
minimax theorem itself.
