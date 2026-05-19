# Speculative Geometry Idea Space

This note condenses the old Claude / GPT conversation into a practical idea map.
It is not an active proof claim. The useful role of this material is to suggest
small experiments that might expose new invariants, obstructions, or better
language for existing cycle and admissibility work.

## Status

The conversation repeatedly proposes modern-geometry language: sheaves,
tropicalization, persistence, spectral sequences, category theory, quantum
deformations, noncommutative parity encodings, and SAT/SOS hybrids. Most of
that language is currently metaphorical. The practical path is to keep only the
parts that can be turned into finite computations or precise small lemmas.

The strongest candidate theme is local-to-global structure for trajectory data:
work with finite windows, residue classes, parity words, or modular covers, then
ask whether locally valid sections glue to actual integer or rational
trajectories.

## Practical Core

### 1. Polynomial and Parity Constraint Systems

Encode a length-$n$ trajectory using variables for values and parity choices.
This turns Collatz or generalized $ax+b$ iteration into a mixed integer
polynomial, SAT/SMT, or linear-congruence feasibility problem.

Concrete experiment:

- Generate parity-word constraints for small $n$.
- Compare three solvers/filters: direct symbolic constraints, SAT/SMT parity
  constraints, and existing cycle denominator / residual-sum formulas.
- Measure whether any solver prunes parity words beyond known admissibility and
  Hercher-style checks.

Research connection:

- This is closest to the current AB / Hercher / cycle-bound program.
- A useful result would be a new family of parity words excluded by a cheap
  congruence, denominator, or growth certificate.

### 2. Sheaf or Descent View of Modular Data

Treat local trajectory data modulo $2^k$, odd primes, or finite residue covers
as local sections. Gluing means compatibility between overlaps or between
successive moduli.

Concrete experiment:

- Build a finite cover from residue classes modulo $2^k$.
- For each patch, store valid one-step or $n$-step affine maps.
- Compute global sections as compatible parity words or trajectory fragments.
- Compare the resulting global-section counts with known admissible word counts.

Possible payoff:

- A genuine local-to-global obstruction would be interesting.
- Even a negative result would clarify whether "sheaf" is only repackaging
  congruence bookkeeping.

### 3. Tropical or Piecewise-Linear Skeletons

The Collatz map is already piecewise affine. A tropical-style summary should
therefore be treated as a max/min or log-growth skeleton, not as literal
tropical algebra unless a precise translation is defined.

Concrete experiment:

- For parity words of length $n$, compute affine maps
  $x \mapsto (3^u x + \rho) / 2^n$.
- Record only coarse data: $n$, $u$, $\rho$, drift
  $\log(3^u/2^n)$, denominator factors, and AB coordinates.
- Visualize the lower envelope or extremal frontier of these summaries.

Research connection:

- This may help organize AB minimax, near-neutral trajectories, and extra-zero
  distance from the AB boundary.
- The useful question is whether the skeleton predicts known hard cases or
  highlights families missed by current searches.

### 4. Persistence Features on Finite Trajectory Spaces

Persistence language is only useful after choosing features. Plausible features
are cycles, near-neutral bridges, denominator factors, admissible-word survival,
or entry into bounded windows as step count or modulus grows.

Concrete experiment:

- Choose a filtration parameter: step count, modulus $2^k$, maximum height, or
  generalized-map parameter $(a,b)$.
- Track when a feature appears and disappears.
- Produce barcode-like summaries only if they reveal stable families not already
  visible in tables.

Research connection:

- This is likely exploratory tooling, not a proof method by itself.
- It may be useful for generalized $ax+b$ maps and rational $Q_{\text{odd}}$
  cycle searches.

### 5. Symbolic Dynamics and Zeta-Style Counts

Parity words form a symbolic dynamical system with arithmetic constraints.
Counting periodic points or admissible words can be organized as a formal zeta
or transfer-matrix problem.

Concrete experiment:

- Count parity words by $(n,u)$ and by admissibility filters.
- Compare raw counts, Hercher-admissible counts, cycle-denominator candidates,
  and realized rational-cycle denominators.
- Ask whether the filtered counts have stable growth rates or unexpected
  periodic structure.

Research connection:

- This could connect the partition-layer and symbolic-coset notebooks to the
  cycle-bound work.

### 6. Noncommutative and Matrix-Product Encodings

Each step can be represented by an affine matrix in homogeneous coordinates.
Products of odd/even matrices encode parity words without expanding every
composition by hand.

Concrete experiment:

- Represent parity words as products of two affine matrices.
- Search for invariants under cyclic rotation, reversal, or conjugacy-like
  transformations.
- Compare with existing `cycle_coordinate_vector` and cyclic denominator
  formulas.

Research connection:

- This is a practical version of the noncommutative/idempotent language.
- It might reveal duplicate structure or faster canonicalization for cycle
  searches.

## Lower-Priority Ideas

Quantum deformations, path integrals, higher categories, motivic integration,
arithmetic D-modules, and Langlands-flavored analogies are currently too
underspecified for direct work. They should remain as background prompts unless
one is reduced to a finite object with an observable that can be computed.

The minimal standard for reviving one of these ideas:

- define the base set;
- define the sections, morphisms, or operators;
- define the invariant being measured;
- show that the invariant distinguishes known examples or excludes a known
  impossible case.

## Suggested Next Experiments

1. **Finite modular gluing prototype.** Use residue classes modulo $2^k$ as a
   cover, compute compatible length-$n$ sections, and compare with existing
   parity-word admissibility.
2. **AB skeleton visualization.** Plot parity words by drift, residual size,
   AB coordinates, and Hercher admissibility to see whether the extra-zero
   obstruction has visible geometry.
3. **Matrix-product canonicalization.** Encode words as affine matrix products
   and test whether cyclic rotations or conjugacy-like reductions remove
   duplicate cycle candidates.
4. **Rational denominator persistence.** Track prime denominator factors that
   survive reduction in rational $Q_{\text{odd}}$ cycles as cycle length grows.

## Archived Source

The original conversation files are archived under
`docs/research/archive/speculative-geometry-convo-archive/`. They are retained
for context, but this note should be used as the working reference.
