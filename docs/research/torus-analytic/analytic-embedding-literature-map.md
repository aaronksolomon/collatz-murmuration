# Analytic Embedding Literature Map

## Purpose

This note preserves the broad literature-search map behind the narrower
`analytic-residue-bridge.md` note. It is a future idea mine for the question:

```math
\text{How can the finite residue object }
\mathbb Z/D\mathbb Z
\text{ be placed in a larger analytic realm?}
```

The motivating modulus in this project is not arbitrary:

```math
D=2^n-3^u.
```

It records a real near-collision of $2^n$ and $3^u$ and an exact congruence

```math
2^n\equiv3^u\pmod D.
```

Any serious analytic bridge should eventually preserve both sides of that
description.

## First Correction

There is no nontrivial additive embedding

```math
\mathbb Z/D\mathbb Z\hookrightarrow\mathbb R
```

because $\mathbb R$ is torsion-free. The useful ambient object must be larger
or different:

- circle or torus quotients such as $\mathbb R/\mathbb Z$;
- roots of unity and cyclotomic fields;
- solenoids or inverse limits of circle covers;
- adeles / $S$-arithmetic spaces carrying real and finite places at once;
- compact harmonic duals and character spaces.

The baseline analytic lift is standard:

```math
\mathbb Z/D\mathbb Z
\cong
\frac{(1/D)\mathbb Z}{\mathbb Z}
\subset
\mathbb R/\mathbb Z,
```

or equivalently

```math
a\pmod D
\longmapsto
e^{2\pi i a/D}.
```

Novelty would not be this embedding itself. Novelty would be an ambient object
where the project-specific residue map, real near-neutrality, cyclic roots, and
$2$/$3$ multiplicative grammar become a usable geometric or spectral problem.

## Search Branch I: Direct Collatz-Adjacent Analytics

This was the first, narrow search branch. It asks which analytic realms are
already present in the Collatz literature.

### Entry Points

1. Bernstein and Lagarias, *The 3x + 1 Conjugacy Map*:
   the shortcut map on $\mathbb Z_2$ is conjugate to the 2-adic shift, parity
   cylinders are natural, and finite maps modulo $2^n$ already appear.
2. Lagarias, *The Set of Rational Cycles for the 3x + 1 Problem*:
   rational periodic parity words are an established ambient enlargement before
   positive-integer divisibility is imposed.
3. Lagarias, *The 3x+1 Problem: An Overview*:
   broad guide to ergodic, Diophantine, symbolic, and generalized-map threads.
4. Weitzer, *An Introduction to $p$-Adic Systems*:
   piecewise residue-class dynamics on $\mathbb Z_p$, block structure, cycle
   trees, and generalized Hensel-type perspectives.
5. Paskos, *Koopman Operators and the $3x+1$-Dynamical System*:
   function-space and Fourier/operator lifts of discrete dynamics.
6. Tao, *Almost All Orbits of the Collatz Map Attain Almost Bounded Values*:
   logarithmic-density and renewal-style analytic control of typical descent,
   useful as a model for what a serious analytic theorem can look like even
   though it is not the exceptional-cycle residue problem here.

### Reading

This branch says that the parity side is already analytic, especially in
$\mathbb Z_2$. It does not directly package the odd finite factors of
$D=2^n-3^u$ together with a real weighted-floor condition on structured words.
That gap is the reason for the focused `analytic-residue-bridge.md` note.

## Search Branch II: Broader Non-Collatz Embeddings

This branch drops "Collatz" from the search and asks what standard analytic
worlds naturally receive finite cyclic residue data.

### A. Circle And Torus Torsion

Residues modulo $D$ are $D$-torsion points on the circle. Multiplication by
$2$ and $3$ become expanding circle endomorphisms:

```math
x\mapsto2x,
\qquad
x\mapsto3x
\quad\text{on }\mathbb R/\mathbb Z.
```

On $D$-torsion the special modulus gives an exact relation after $n$ and $u$
steps. Search around:

- $\times2,\times3$ dynamics on tori;
- commuting expanding endomorphisms;
- torsion points under toral semigroup actions;
- Furstenberg-style measure rigidity, entropy, and joinings;
- symbolic codings of toral endomorphisms.

### B. Finite Fourier And Pontryagin Duality

Finite cyclic quotients, circles, real vector groups, and $p$-adic groups all
fit into harmonic analysis on locally compact abelian groups. Search around:

- finite Fourier analysis on $\mathbb Z/D\mathbb Z$;
- Pontryagin duality;
- harmonic analysis on compact abelian groups;
- Fourier decay for constrained symbolic measures;
- spectral measures and Riesz-product-like constructions.

This is the most immediate route from $\rho(b)\pmod D$ to a testable analytic
observable.

### C. Cyclotomic Fields And Roots Of Unity

The map $a\mapsto \zeta_D^a$ promotes residues to roots of unity and hence to
the cyclotomic field $\mathbb Q(\zeta_D)$. Search around:

- cyclotomic fields and Galois orbits;
- Minkowski embeddings of number fields;
- roots-of-unity sums;
- Gauss and Ramanujan sums;
- lacunary exponential sums;
- subset sums and weighted sums modulo composite moduli.

This route is attractive because $\rho(b)$ is itself a structured weighted sum
of powers of $2$ and $3$.

### D. Solenoids

Solenoids are inverse limits of circle covers. They naturally mix circle
geometry with compatible finite quotient data and, in $p$-adic versions, with
profinite or $p$-adic transverse structure. Search around:

- $p$-adic solenoids;
- universal solenoid;
- inverse limits of tori;
- algebraic actions and entropy on solenoids;
- real-leaf / profinite-transversal descriptions.

This is a strong candidate for a larger real-plus-finite geometric home when
many moduli should be remembered simultaneously.

### E. Adeles And $S$-Arithmetic Dynamics

Adeles package the real completion and finite local completions. Search around:

- adelic harmonic analysis;
- $S$-arithmetic dynamics for $S=\{2,3\}$;
- arithmetic dynamics and local heights;
- product formula viewpoints;
- linear fractional or algebraic dynamical systems over adeles;
- $S$-unit equations and near-collisions of powers.

This is the most literal local-global language for a real near-collision plus
finite prime-power residue constraints.

### F. Bohr And Profinite Compactifications

The Bohr compactification packages almost-periodic character data; profinite
completion packages finite quotients. Search around:

- Bohr compactification of $\mathbb Z$;
- profinite versus Bohr completions;
- almost-periodic sequences;
- compactifications determined by finite-image characters.

This is conceptually close to "all residue quotients inside an analytic body,"
though it may be too universal for a sharp theorem.

### G. Mechanical Words, Rotations, And Cut-And-Project

This is the word-side analytic geometry. AB / mechanical survivors already
suggest rotation codings and balanced words. Search around:

- Christoffel and Sturmian words;
- mechanical words;
- discrepancy-constrained symbolic languages;
- torus rotations and codings;
- cut-and-project sets and model sets;
- bounded-defect perturbations of low-complexity words.

This branch becomes central if the weighted-loss survivor class is mechanical
structure plus controlled defects.

### H. Sparse $S$-Unit Sums

The denominator is an $S$-unit difference and the numerator is a structured
sum with $2$/$3$ weights. Search around:

- $S$-unit equations;
- linear forms in logarithms;
- sparse weighted sums of powers;
- additive combinatorics of multiplicative semigroups;
- exponential sums over lacunary or multiplicative sequences.

This branch may speak most directly to divisibility of $\rho$ by
$2^n-3^u$.

## Intuitive Ranking

Ranked by likely value to this project after the next weighted-loss experiments:

1. **Mechanical words + finite Fourier / cyclotomic residue sums.**
   This best matches the expected high-floor survivor class and immediately
   yields computable residue statistics.
2. **Circle or torus $\times2,\times3$ dynamics.**
   This is the cleanest real analytic realization of $D$-torsion and the
   $2$/$3$ multiplicative skeleton.
3. **Solenoids.**
   Best larger home for compatible circle and finite quotient data across
   moduli.
4. **Adelic / $S$-arithmetic dynamics.**
   Best eventual local-global language, but probably premature until one local
   residue statistic matters.
5. **Sparse $S$-unit sums.**
   Strong algebraic relevance to $\rho$ and $D$, but the right word-family
   formulation is not yet clear.
6. **Bohr / profinite compactification.**
   Good conceptual mine, lower immediate traction.
7. **Generic operator-theoretic lifts.**
   Useful background, but too broad unless tied to a concrete constrained word
   transfer operator.

## Concrete Bridge Requirements

A future analytic program should not begin with all rows and all words. It
needs:

1. a weighted-floor survivor class $\mathcal F$;
2. one row and one factor $p^a\mid D$;
3. an analytic observable such as a Fourier coefficient or transfer operator;
4. the cyclic-root requirement on the vector

   ```math
   (\rho_0,\rho_1,\ldots,\rho_{n-1})\pmod{p^a};
   ```

5. a comparison against generic fixed-row words.

Without those inputs, the broad embedding language remains orientation rather
than a proof route.

## First Searches To Reopen Later

Use these search phrases when the analytic program becomes active again:

- `times 2 times 3 dynamics torus torsion points joinings entropy rigidity`
- `finite Fourier analysis constrained symbolic measures cyclic group`
- `cyclotomic roots of unity sums lacunary exponential sums modulo composite`
- `p-adic solenoid real profinite transversal algebraic actions`
- `adelic S-arithmetic dynamics local heights S-unit equations powers`
- `Christoffel Sturmian mechanical words arithmetic residue sums`
- `cut and project bounded discrepancy symbolic coding arithmetic`
- `Bohr compactification profinite completion integers finite characters`

## Related Local Notes

- `analytic-residue-bridge.md` narrows this map to the first concrete residue
  experiment.
- `../surveys/near-neutral-trajectories.md` identifies the weighted-loss survivor problem
  that should precede a serious analytic bridge.
- `../cycle-bounds/cyclic-matrix-lattice-program.md` records an orthogonal integral-lattice
  view of the same cyclic candidate space.
