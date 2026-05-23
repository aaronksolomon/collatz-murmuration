# Analytic Residue Bridge

## Purpose

This note records a first theoretical detour around the finite arithmetic object
now visible in the cycle program:

```math
D(n,u)=2^n-3^u,
\qquad
D\mid \rho_k(b)
```

for every cyclic root of an integer cycle candidate. The motivating question is
whether the residue problem can be embedded into a larger analytic setting that
also sees the real near-neutral and high-floor constraints.

The near-term goal is not a broad analogy. It is to identify a concrete bridge
object that could be tested on the structured survivor classes arising from the
AB / weighted-loss program.

The broader search map, including non-Collatz embedding directions and an
intuitive ranking, is kept separately in
`analytic-embedding-literature-map.md`.

## Literature Entry Points

The existing literature already supplies several partial analytic realms.

1. **The 2-adic parity side is not ad hoc.** Bernstein and Lagarias study the
   3x+1 conjugacy map on $\mathbb Z_2$: the Collatz map on $\mathbb Z_2$ is
   conjugate to the 2-adic shift, the parity sequence is encoded by the inverse
   conjugacy, and the induced maps modulo $2^n$ are part of the theory.
2. **Rational periodic parity words are already a natural ambient space.**
   Lagarias's rational-cycle work treats periodicity beyond positive integers,
   which matches this project's use of rational cyclic parity words before
   applying integer divisibility.
3. **There are broader $p$-adic Collatz-like systems.** Weitzer's
   $p$-adic-system framework packages piecewise residue-class dynamics on
   $\mathbb Z_p$, digit expansions, block structure, and cycle trees.
4. **There are analytic lifts of Collatz dynamics.** Koopman-operator work
   lifts the discrete map to operators on function spaces and uses Fourier
   analysis on sign sequences. Tao's almost-all result is a different analytic
   reference point: it shows that logarithmic-density and renewal-style
   machinery can capture typical descent behavior, though it does not directly
   solve the finite cyclic residue constraint here.

These references show that "Collatz into analysis" is already real in several
directions. They do **not** yet provide the bridge needed here.

## Current Gap

The current project has two pieces that live in different places.

### Archimedean geometry

For a word $b$ in a fixed row:

- $u\log_2 3-n$ controls multiplicative near-neutrality;
- the reciprocal-prefix functional controls the cycle-coordinate floor;
- AB / mechanical words are the extremal low-discrepancy side of that geometry;
- integer near-return experiments expose realized long windows and excursion
  supply.

### Finite arithmetic

For the same word:

- $\rho_k(b)$ is an integer cyclic numerator at root $k$;
- the positive integer cycle condition requires divisibility by
  $D=2^n-3^u$ at every root;
- prime-power factors of $D$ split the divisibility problem into local residue
  constraints.

The missing bridge is an analytic object that sees both:

```math
\text{high-floor / weighted-flat word geometry}
\quad\text{and}\quad
\rho_k(b)\pmod{p^a}
```

for prime powers $p^a\mid D$.

## What A Concrete Bridge Needs

A useful first bridge should have four ingredients.

1. **A structured word ensemble.** Do not start from all words in a row.
   Start from a class that the geometric side naturally exposes:
   mechanical words, bounded weighted-loss defect families, or high-floor
   survivors from a controlled experiment.
2. **A local arithmetic target.** Do not begin with all of $D$. Choose one
   prime-power factor $p^a\mid D$ and study the cyclic numerators modulo
   $p^a$.
3. **A distribution or spectral question.** For the chosen ensemble, ask for a
   quantity that analysis can estimate, for example:

   ```math
   \sum_{b\in\mathcal F}
   e_{p^a}\!\left(t\rho_0(b)\right),
   ```

   or the joint analogue over several cyclic roots. Nontrivial cancellation
   would say the residue hits are not coherently concentrated; failure of
   cancellation would reveal arithmetic rigidity in the survivor class.
4. **Cyclic compatibility.** A true candidate needs the divisibility condition
   for every root. The bridge must eventually track how cyclic shift transforms
   the numerator residue vector

   ```math
   (\rho_0,\rho_1,\ldots,\rho_{n-1})
   \pmod{p^a}.
   ```

An adelic packaging becomes meaningful only after the local problem is clear:
the real place carries weighted-floor geometry, the $p$-adic / finite places
carry residue and valuation constraints, and the global candidate must satisfy
all of them simultaneously.

## Nearby Analytic Models

Several concrete toolkits are plausible before any Langlands-scale analogy.

### Finite Harmonic Analysis

For a fixed factor $q\mid D$, view

```math
b\mapsto \rho_0(b)\pmod q
```

as a weighted word-sum map into $\mathbb Z/q\mathbb Z$. Fourier coefficients of
the pushforward measure on residues are the first test of equidistribution or
structured bias. This is the most direct route from the current code objects to
analysis.

### Transfer Operators And Automata

The numerator is built by multiplying by powers of $2$ and $3$ along a word.
For a constrained word language, one can try a finite-state transfer operator
whose states include:

- residue modulo $q$;
- constrained defect / discrepancy state;
- possibly a weighted-loss state or bound.

This could count or bound residue hits without enumerating all words.

### Primewise $p$-Adic Structure

Factor $D$ and study valuations and residue obstructions prime by prime. The
question is whether high-floor word classes interact with primes dividing
$2^n-3^u$ differently from generic fixed-row words.

### 2-Adic Parity Versus Odd Residues

The 2-adic conjugacy cleanly encodes parity cylinders. The cycle denominator
$D$ is odd on positive rows, so the integer-cycle residue obstruction is not
merely the same 2-adic cylinder story. A bridge has to relate the 2-adic parity
parameterization to odd finite factors of $D$, rather than assuming the
existing $\mathbb Z_2$ conjugacy already solves that part.

## First Testable Question

The smallest useful experiment is:

```math
\text{For one dangerous or moderately sized row and one }p^a\mid D,
\text{ how are }\rho_0(b)\pmod{p^a}
\text{ distributed on a weighted-flat defect family?}
```

Compare:

- all fixed-row samples;
- AB / mechanical words and controlled defect families;
- realized integer near-return words when available.

Record:

- residue hit rate at $0$;
- largest nontrivial Fourier coefficients;
- $\gcd(D,\rho_0,\ldots,\rho_{n-1})$;
- how these change under cyclic root requirements.

If the structured survivor family shows no arithmetic contraction relative to
generic words, the analytic bridge is not yet sharp enough. If it exhibits
strong residue bias or a small transfer-operator description, that becomes the
first concrete route toward a global real-plus-finite framework.

## First Exact Pilot

The first finite probe now lives in `tools/probe_residue_families.py`.  It keeps
the experiment intentionally small: one exact fixed row, one modulus dividing
$D$, and several parity-word families in that row.

The first checked rows were:

- row $(15,9)$ with $D=5\cdot2617$, probing modulo $2617$;
- row $(18,11)$ with $D=11\cdot7727$, probing modulo $11$.

The row $(15,9)$ scan is interesting because the obstruction table already
shows the `2617` divisor absorbed more often than the random divisor baseline
in the full exact row.  The first family table gives two canonical-root zero
hits among `335` necklaces and one of those hits inside the tiny high-floor /
AB-admissible side.  That is a lead, but the modulus is much larger than the
row sample and the structured families there have only a few words.  The
size-matched baseline now makes the caution sharper: under the default
complement baseline, samples of size `3` or `4` usually have no zero hits, so
the structured hit is visible, but a single hit in such a tiny family is still
not a stable macroscopic bias.

The row $(18,11)$ modulo `11` is the better calibration check.  The full exact
primitive row has zero-hit rate close to `1/11` and a small largest nontrivial
Fourier coefficient.  The same table reports no zero hits among the first
high-floor or AB-admissible subfamilies.  With size-matched baselines, those
zeros sit below the random same-row median, while `long_one_run` stays close to
baseline.  That separation is worth repeating on other rows, but the immediate
lesson is methodological: the pilot must print family sizes, residue support,
and same-size calibration before spectral language is interpreted.

The first cyclic-root expansion did not separate `root0`, `any root`, and
`all roots` on these two rows: the local hits that appear are already
full-vector hits modulo the tested factor.  That should not be assumed in
larger rows, but it means the first lead is not merely a bad choice of cyclic
root.

A small completeness pass over modest factors on the next exact rows mostly
reinforces the diagnostic reading:

- row $(20,12)$ modulo `59`: the full row is close to the `1/59` rate, while
  the `AB floor >= 0.9` bucket has no hits among `2` words;
- row $(23,14)$ modulo `79`: the full row is close to the `1/79` rate, while
  both `AB floor >= 0.9` and `ab_admissible` have no hits;
- row $(24,15)$ modulo `13`: the high-floor buckets behave close to the
  same-size baseline, with two hits among `19` high-floor words.

These tables are useful as calibration, but the broader lesson is negative for
a generic residue program: small-factor residue statistics mostly look like
random cyclic-group behavior unless a much sharper word class is imposed.

Next refinements:

1. use the new size-matched baseline columns in
   `tools/probe_residue_families.py` before interpreting small structured
   families; the first baseline samples same-size subsets from the fixed-row
   necklace universe and reports `zero hits` and residue-support quantiles;
2. interpret the new cyclic-root columns separately: `zero hits` and
   `root0 absorbed q` are canonical-root diagnostics, `any root 0` detects a
   weaker local contact with the residue obstruction, and `all roots 0` /
   `full absorbed q` is the actual full-vector local requirement;
3. revisit larger moduli only when the family is large enough or a transfer
   description replaces brute empirical Fourier scans.

## Literature To Revisit

- Daniel J. Bernstein and Jeffrey C. Lagarias, *The 3x + 1 Conjugacy Map*.
- Jeffrey C. Lagarias, *The Set of Rational Cycles for the 3x + 1 Problem*.
- Jeffrey C. Lagarias, *The 3x+1 Problem: An Overview*.
- Mario Weitzer, *An Introduction to $p$-Adic Systems*.
- Terence Tao, *Almost All Orbits of the Collatz Map Attain Almost Bounded
  Values*.
- Apostolos D. Paskos, *Koopman Operators and the $3x+1$-Dynamical System*.

For the wider non-Collatz search phrases and ambient-space options, see
`analytic-embedding-literature-map.md`.
