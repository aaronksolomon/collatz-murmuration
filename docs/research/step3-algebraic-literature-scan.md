# Step 3 Algebraic Literature Scan

Date: 2026-06-16

Status: broad non-Collatz literature scan for the algebraic formulation spike.
This is a companion note to `step3-algebraic-formulation-spike.md`.  The goal
is not to find an existing proof of our problem, but to identify machinery that
may apply to the target:

```math
r_w<2^B,\qquad
|\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w
\quad\Longrightarrow\quad
F_A(w)\le \Theta(n,u,B,Q).
```

## Search Scope

The search intentionally avoided narrow Collatz phrasing and focused on:

- $2$-adic and $p$-adic symbolic codings;
- finite automata / transducers for $p$-adic digit sets;
- symbolic dynamics with constrained weighted sums;
- rotation sets and thermodynamic formalism;
- subadditive / max-plus / calibrated-subaction methods;
- sparse polynomial and local-field feasibility as a low-priority analogy.

## Main Takeaway

There appears to be no ready-made theorem for the exact AB integer-supply
obstruction.  However, there are four tool families that look genuinely
relevant:

1. **$p$-adic path-set fractals and automata.**
   These are the closest match to low-entry parity-cylinder languages.
2. **Rotation sets / symbolic constrained averages.**
   These may help turn many observables into a convex or polyhedral frontier.
3. **Thermodynamic and subadditive formalism.**
   These are natural for lower-envelope and minimum-prefix observables.
4. **Ergodic optimization / max-plus calibrated subactions.**
   These are closest to the Green-kernel / lower-envelope response picture.

The likely proof route is not one imported theorem.  It is a hybrid:

```text
$2$-adic automaton for low-entry / near-return supply
  + symbolic Green or max-plus floor response
  + convex/separating frontier inequality.
```

## Relevant Literature Threads

### 1. $p$-Adic Path-Set Fractals And Automata

Abram and Lagarias study closed subsets of $\mathbb Z_p$ described by paths in
a finite automaton.  They show closure under addition, multiplication by
$p$-integral rationals, and Minkowski sums, and give computable Hausdorff
dimension formulas.

Reference:

- William Abram and Jeffrey C. Lagarias, "p-adic path set fractals and
  arithmetic", arXiv:1210.2478,
  <https://arxiv.org/abs/1210.2478>

Why it matters:

- Low-entry constraints are conditions on the $2$-adic digit expansion of
  $r_w$.
- The triangular recurrence for $r_w$ may define a graph-directed / automaton
  language after state augmentation.
- Arithmetic closure results are relevant because our hard equation combines
  a $2$-adic object $r_w$ with the archimedean numerator $\rho_w$ through
  $\rho_w-D_{n,u}r_w$.

Limit:

- Their objects are $p$-adic digit sets.  Our constraint also includes a
  weighted real/archimedean floor functional, so this is only the integer
  supply half.

Hare and Vavra study $p$-adic self-similar sets/measures and their relation to
$p$-adic path-set fractals.  They construct transducers and compute dimensions
under structural hypotheses.

Reference:

- Kevin G. Hare and Tomas Vavra, "Self-similar sets and self-similar measures
  in the p-adics", J. Fractal Geom. 11 (2024), 247-287,
  <https://ems.press/content/serial-article-files/48830>

Why it matters:

- The transducer/dimension perspective may be useful for counting low-entry
  languages or proving they have entropy loss.
- Their "unique essential class" language is a useful pattern for separating
  transient low-entry states from typical symbolic behavior.

### 2. $p$-Adic Transducers, Automatic Sequences, And 1-Lipschitz Maps

There is a literature connecting $p$-adic 1-Lipschitz maps, van der Put
series, automatic sequences, and finite Mealy automata.

Reference:

- "Solenoidal maps, automatic sequences, van der Put series, and Mealy
  automata", Journal of the Australian Mathematical Society,
  <https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/solenoidal-maps-automatic-sequences-van-der-put-series-and-mealy-automata/1570497EC52C85088ADA17A22F838D2F>

Why it matters:

- `parity_cylinder_residue` is produced by a triangular $2$-adic recurrence.
- A finite or controlled transducer representation of the low-entry condition
  would make exact counting and entropy bounds much more plausible.

Limit:

- Our state may not be finite without truncation because offsets and odd-count
  weights grow.  The useful version may be bounded-width automata at fixed
  entry cap $B$, then an asymptotic argument in $B$.

### 3. Rotation Sets For Subshifts Of Finite Type

Ziemian proved that rotation sets for transitive subshifts of finite type and
locally constant vector potentials are convex polyhedra, with periodic
rotation vectors dense.

Reference:

- Krystyna Ziemian, "Rotation sets for subshifts of finite type",
  Fundamenta Mathematicae 146.2 (1995), 189-201,
  <https://matwbn.icm.edu.pl/ksiazki/fm/fm146/fm14628.pdf>

Why it matters:

- Our data increasingly looks like a multi-coordinate frontier problem:
  floor, Green loss, mass delay, entry, phase, and return quality.
- If a finite-state model captures a useful approximation of these observables,
  the reachable frontier may become a convex/polyhedral rotation set problem.

Limit:

- AB floor and $\rho_w$ are not locally constant in the raw shift.  We would
  need state augmentation or approximation by finite memory observables.

### 4. Multifractal / Large-Deviation Theory For Birkhoff Averages

Pesin and Weiss study Birkhoff-average level sets and large deviations for
one-sided subshifts of finite type and Holder functions.

Reference:

- Yakov Pesin and Howard Weiss, "The multifractal analysis of Birkhoff
  averages and large deviations",
  <https://yakovpesin.com/papers/birkh.pdf>

Why it matters:

- AB-like floor geometry can likely be approximated by constraints on weighted
  prefix-mass distribution.
- If low-entry/near-return supply can be expressed as a symbolic constraint,
  large-deviation machinery may estimate the entropy cost of simultaneously
  maintaining AB-like mass recovery.

Limit:

- This is naturally measure/entropy machinery, not a deterministic exclusion.
  It may prove scarcity before it proves impossibility.

### 5. Subadditive Thermodynamic Formalism

Lower-envelope and minimum-prefix observables are subadditive or max/min-plus
in flavor.  General subadditive thermodynamic formalism gives a variational
principle for pressure.

Reference:

- Yongluo Cao, De-Jun Feng, Wen Huang, "The thermodynamic formalism for
  sub-additive potentials", Discrete Contin. Dyn. Syst. 20 (2008), 639-657,
  <https://www.aimsciences.org/article/doi/10.3934/dcds.2008.20.639>

Why it matters:

- The AB floor is a minimum over cyclic coordinates.
- Green/lower-envelope response naturally leads to subadditive or almost
  additive potentials.
- A pressure gap for the low-entry high-floor language would be a strong
  theorem-like result.

Limit:

- General pressure theory does not by itself identify the concrete separating
  functional.  We still need the integer-specific cone or automaton.

### 6. Ergodic Optimization, Max-Plus, And Calibrated Subactions

Ergodic optimization studies maximizing orbits/measures and calibrated
subactions.  In symbolic dynamics, Aubry-Mather-style formulations introduce
subactions and Mañe potentials.  This is close in spirit to our "Green kernel"
and lower-envelope response.

References:

- Oliver Jenkinson, "Ergodic optimization in dynamical systems",
  Ergodic Theory and Dynamical Systems,
  <https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/ergodic-optimization-in-dynamical-systems/15A8F80886AACE1202C961788A08AECC>
- Eduardo Garibaldi and Artur O. Lopes, "On the Aubry-Mather theory for
  symbolic dynamics", arXiv:math/0608431,
  <https://arxiv.org/abs/math/0608431>
- Regularity of calibrated sub-actions and Sturmian optimization,
  <https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/regularity-of-calibrated-subactions-for-circle-expanding-maps-and-sturmian-optimization/59185F48548D508F16EC57760D4A721B>

Why it matters:

- AB appears to be an optimizer or near-optimizer of a floor/lower-envelope
  functional.
- The H2/H4 work suggests perturbations are governed by a Green-like response
  plus barrier/overlap corrections.
- Calibrated subactions and max-plus Lax-Oleinik operators may provide the
  right abstract language for "AB-local danger" and "floor loss."

Limit:

- Classical ergodic optimization usually optimizes Birkhoff averages or
  locally regular potentials.  Our floor is a cyclic finite-row minimum with
  exact arithmetic constraints.  We likely need a finite-row adaptation.

### 7. Sparse / Lacunary Polynomial Analogy

The equation $\rho_w-D_{n,u}r_w\approx 0$ has the flavor of a sparse weighted
integer relation because $\rho_w$ is a sum of terms $2^i3^{u-1-s_i}$.  Sparse
polynomial and local-field feasibility results may provide useful analogies,
but this looks lower priority.

Reference:

- Bjorn Poonen, "Zeros of sparse polynomials over local fields of
  characteristic p",
  <https://math.mit.edu/~poonen/papers/sparse.pdf>

Why it matters:

- It may suggest methods for bounding exceptional near-cancellations in
  lacunary local-field settings.

Limit:

- Our variable is the word itself, not a field element solving one sparse
  polynomial equation.  This is an analogy, not a direct framework.

## What This Suggests For Our Next Work

### A. Build The Low-Entry Constraint As A Language

Try to model

```math
r_w<2^B,\qquad
|\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w
```

as a finite or truncated automaton / weighted transducer.

Immediate tasks:

1. write the bit-by-bit recurrence for $r_w$ with explicit state variables;
2. add a running approximation to $\rho_w-D_{n,u}r_w$;
3. ask what finite state is needed to certify entry cap $B$ and return bits
   $Q$;
4. compute entropy/growth of the accepted language as $n$ grows.

This is the most natural use of the $p$-adic path-set literature.

### B. Convert Floor To A Max-Plus / Green Subaction

Treat AB floor as an optimization problem:

```math
F_A(w)=\frac{\min_j Y_w(j)}{\min_j Y_A(j)}.
```

Then try to define an AB calibrated subaction or finite-row Green kernel whose
defect response measures how local moves lower the floor.

Immediate tasks:

1. define the AB-local danger class by lower-envelope inequalities, not by
   Hamming distance;
2. express H2 moves as generators of a source cone;
3. use H4 data to identify the barrier/overlap correction;
4. formulate the target as cone separation between integer-supply sources and
   AB-local low-energy sources.

This is where the Green kernel and accumulated symbolic response information
should enter.

### C. Use Rotation-Set Thinking For The Frontier

Represent each word by a vector:

```text
(floor loss, Green loss, mass delay, entry bits, return error, ...)
```

If a finite-memory model can approximate these coordinates, then the reachable
frontier may be attacked as a rotation-set or constrained-pressure problem.

Immediate tasks:

1. pick a finite-state approximation to floor/Green;
2. compute the convex hull / support function of symbolic controls;
3. compute the same support function under low-entry automaton constraints;
4. look for a separating linear functional that survives row scaling.

This may produce a proof-facing certificate before a full closed-form theorem.

### D. Keep Deterministic And Entropy Claims Separate

The literature splits naturally:

- automata/path-set methods can give exact language and dimension/entropy
  statements;
- large deviations and pressure can show rarity;
- calibrated subactions/Green kernels can show optimization gaps.

For Collatz-cycle exclusion, scarcity alone may not be enough.  The stronger
goal is deterministic:

```math
\sup_{w\in\mathcal S(n,u,B,Q)} F_A(w)
<
\text{cycle threshold}.
```

But an entropy or pressure gap could still be a useful intermediate result,
especially if it identifies the missing separating functional.

## Current Best Strategy

1. **Prove the elementary algebraic lemmas.**
   Low-entry slice and phase-entry-return identity are immediate foundation.
2. **Build a truncated low-entry/near-return automaton.**
   This makes the hard constraint explicit and testable in a theorem-like
   finite-state language.
3. **Attach the Green/lower-envelope response to that automaton.**
   This is the novel core: show accepted low-entry near-return words cannot
   remain in the AB-local low-energy cone.
4. **Search for a finite support-function certificate.**
   Try to find a linear or max-plus separating functional:

   ```math
   a\cdot\text{entry defect}
   +b\cdot\text{return defect}
   +c\cdot\text{Green response}
   -d\cdot\text{floor}
   \ge 0.
   ```

5. **If no finite certificate appears, retreat to entropy/pressure.**
   Prove that high-floor low-entry near-return words are exponentially sparse,
   then decide whether that can still contribute to cycle exclusion.

## Bottom Line

The literature supports the direction but does not solve the problem.  The
most relevant imported ideas are:

- finite automata/transducers for $p$-adic digit constraints;
- path-set fractal entropy/dimension for low-entry languages;
- symbolic rotation sets for multi-observable frontiers;
- subadditive thermodynamic formalism for lower-envelope quantities;
- max-plus calibrated subactions for the Green kernel / AB optimizer picture.

The geometric Green kernel is still central, but it should be paired with an
explicit $2$-adic automaton or transducer for the low-entry near-return
constraint.  The main missing theorem is the bridge:

```text
low-entry 2-adic supply language
  -> constrained Green source cone
  -> AB floor loss.
```
