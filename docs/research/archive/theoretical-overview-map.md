# Theoretical Overview Map

> **Status: Legacy / Candidate for Archiving**
>
> This document predates the ABC program framing (Archimedean--Beatty--Carry,
> 2026-06-25) and the `theory-result-index.md` catalog (2026-06-29).  It is
> no longer actively maintained.  For current orientation use:
> - `thread-map.md` — active research thread map with ABC program section
> - `theory-result-index.md` — canonical named-result catalog with status labels
> - `integer-admissibility/abc-program-directions.md` — ABC synthesis
> - `integer-admissibility/abc-layer0-results.md`,
>   `integer-admissibility/abc-layer1-results.md`,
>   `integer-admissibility/abc-layer2-results.md` — current result-facing ABC status
>
> Retained here for historical context (SNF framing, generalized `mx+d` setup,
> Diophantine analogies).  Candidate for moving to `archive/`.

This note gives a high-level map of the current Collatz research threads in this
repository. It is meant as orientation rather than a proof note: where the
recent matrix/SNF work sits, what it clarifies, and which analogies to larger
Diophantine problems seem technically grounded.

## Central Tension

The accelerated Collatz map has a simple presentation, but the integer problem
combines three difficult layers:

- symbolic dynamics of parity words;
- divisibility in moving cyclic quotients;
- height control for integer orbits.

For a fixed cyclic parity word `b` of length `n` and odd count `u`, the rational
cycle exists automatically. The integer problem asks whether the rational cycle
coordinate lands in the integer lattice with the right parity and sign.

The recent sparse-matrix formulation makes this precise. The cyclic matrix
`A_b` has cokernel

```math
\mathbb{Z}^n/A_b\mathbb{Z}^n
  \cong
  \mathbb{Z}/|2^n-3^u|\mathbb{Z}.
```

Thus, for fixed `b`, integrality is a single cyclic obstruction:

```math
2^n-3^u \mid \rho_k(b).
```

This is a simplification of the obstruction space, not a solution of the
integer problem. The difficult object is the interaction between the moving
denominator

```math
D(n,u)=2^n-3^u
```

and the special Collatz residue family $\rho_k(b)$.

## What the SNF Work Gives

The Smith normal form result says that the matrix side is not hiding many
independent lattice obstructions. For each parity word, the full integer-lattice
obstruction collapses to one residue in a cyclic group.

This gives useful structure:

- rational existence and integer integrality are cleanly separated;
- rotations are naturally handled by the cyclic quotient;
- local prime-factor obstruction profiles can be measured by
  $\gcd(D,\rho)$;
- generalized `mx+d` cycle searches become exact divisor tests.

The same framework extends to odd multiplier `m` with denominator

```math
D_m(n,u)=2^n-m^u.
```

For a parity word `b`, define

```math
d_{\min}(b;m)
  =
  \frac{|2^n-m^u|}{\gcd(|2^n-m^u|,\rho_m(b))}.
```

Then the word closes integrally in an `mx+d` map exactly when
`d_min(b;m) | d`, after which parity correctness, sign, and primitivity remain
to be checked.

This turns generalized-map cycles into a precise experimental probe: words with
small `d_min` are near misses for ordinary closure and actual cycles in nearby
`mx+d` systems.

## Where the Crux Remains

The quotient group is simple:

```math
\mathbb{Z}/D\mathbb{Z}.
```

The hard part is that `D` moves with `(n,u)`, can be anomalously small near

```math
\frac{u}{n}\approx \frac{1}{\log_2 3},
```

and has volatile factorization. Under a random-residue model, a row has expected
cycle-hit scale roughly

```math
\frac{1}{n}\binom{n}{u}\frac{1}{|2^n-3^u|}.
```

This makes most rows sparse, but exceptional near-collisions between powers of
`2` and powers of `3` are exactly where the heuristic is weakest. In this sense,
Collatz lives at the interface between symbolic dynamics and exponential
Diophantine arithmetic.

The recent experiments support this view:

- prime-denominator rows behave like random residue spaces with almost no
  absorbed obstruction;
- composite-denominator rows show sporadic large absorbed factors;
- the first cross-multiplier row-guided scan isolates the `m=5`,
  $(n,u)=(7,3)$ row as a small-denominator closure-rich case and points to its
  factor-rich scaled row $(14,6)$ as a sharper absorption test;
- long low-offset `mx+d` cycles exist, but blind random sampling at larger
  lengths finds essentially nothing.

The shifted-rho dyadic affine cascade adds one more clarified layer: much of
the rooted numerator landscape can be studied before the denominator is
restored.  On a fixed row $(n,u)$, the shifted coordinate
$(2^{n+3}-\rho)/3^u$ is an affine reparameterization of rooted $\rho$, giving
rooted adjacent-swap monotonicity and explicit rooted extrema.  This is
numerator-side structure, not a divisibility result; the open bridge is how it
interacts with cyclic roots $\min_k \rho_k(b)$ and the moving denominator
$D(n,u)$.

The Hamming-`2` AB-local work is the first proof-facing cyclic version of that
bridge: `ab-h2-large-row-deficit-proof.md` uses exact two-impulse Green
factorization, AB-well slack, and finite local templates to explain the
observed $1/n$ candidate-minimum loss near the balanced word.

For the cyclic extremal endpoints, existing Collatz literature should be
treated as the baseline: the low one-block side is the circuit side, and the
high balanced side is the high-cycle / Christoffel side.  Knight's high-cycle
paper is available as a HAL preprint at
<https://hal.science/hal-04261183/file/main.pdf>.

## Comparison With Other Integer Problems

Collatz resembles several large-number Diophantine problems in shape, though not
necessarily in available machinery.

### Odd Perfect Numbers

Odd perfect numbers have a simple statement, many modular and valuation
constraints, huge lower bounds, and no final contradiction. The analogy is the
accumulation of local restrictions without a known global obstruction.

### Fermat's Last Theorem

Fermat's theorem shows that a simple integer equation may require a lift to a
much richer structure before rigidity appears. The caution for Collatz is that
no comparable lifted object is currently known. A useful lift would need to
turn parity words, cyclic quotients, and $\rho$ residues into an object with
strong invariants rather than just new language.

### Catalan, Pillai, and S-Unit Problems

These are closer to the denominator side. Collatz repeatedly encounters
quantities of the form

```math
2^n-3^u.
```

Results on perfect-power gaps, S-unit equations, and linear forms in logarithms
control related exponential Diophantine phenomena. They explain why exact or
near power collisions are rare, but they do not directly control the
exponentially many Collatz residues $\rho(b)$.

### `abc`-Type Heuristics

The `abc` viewpoint is morally nearby because it concerns additive relations
among numbers with constrained prime factors. It reinforces the idea that
$2^n-3^u$ should usually be arithmetically large and complicated. But a direct
Collatz application would still have to handle the structured residue family,
not only the denominator size.

## Three Worlds

### Rational Odd Space

In $Q_{\text{odd}}$, every parity word has a rational cycle solution. This
makes the space much more explorable: denominator persistence, rational cycles,
and realized parity patterns can be studied without immediately confronting
integer lattice membership.

A plausible research direction is to ask which denominator factors are realized
by rational cycles and how those factors persist under iteration.

### Real Dynamics

Over $\mathbb{R}$, piecewise-affine maps and generalized `ax+b` systems can
be studied with attractor, invariant-set, and symbolic-dynamics tools. This
world supplies language for stability, basins, and periodic orbit structure.

The limitation is that real attractor theory usually ignores the divisibility
and height constraints that define the integer problem.

### Integer Dynamics

Over $\mathbb{Z}$, symbolic dynamics must pass through a moving arithmetic
filter. This is the hostile interface:

```text
parity word -> rational affine cycle -> cyclic quotient obstruction -> integer orbit
```

The current matrix/SNF result clarifies the interface but does not remove it.

## Current Status Of The Q-Odd Route

The recent experiments make the role of $Q_{\text{odd}}$ sharper.  It is the
right ambient space for exact rational coordinates and the right source of the
cyclic quotient normal form, but it is too relaxed to impose the missing
integer-cycle constraints by itself.

The current status note is `q-odd-status.md`.  Its practical conclusion is:

- $Q_{\text{odd}}$ closure explains the rational fixed point
  $\rho(b)/D(n,u)$ for every parity word;
- the Smith normal form result reduces fixed-word integrality to one finite
  residue condition in $\mathbb{Z}/D\mathbb{Z}$;
- first-pass floor, block, and residue probes do not show a statistic strong
  enough to bound integer cycle lengths;
- the remaining obstruction is the residual geometry of integer realization:
  which integer cylinders can approach the rational point closely enough, and
  why the positive-integer m-cycle constraints are much stronger than the
  rational ambient model.

So $Q_{\text{odd}}$ is now best treated as infrastructure and a negative-control
space.  A future cycle-bound push should start from integer admissibility,
Hercher / Simons-style block constraints, or a new external analytic object,
then use the cyclic quotient only where it gives exact coordinates.

## Integer And Rational Sequence Structure

The first AB weighted-survivor program adds a practical warning to the
three-world picture.  The rational fixed-row problem can have a sharp extremal
word without producing a small class of integer-relevant near-extremal words.
The AB minimax theorem is still a real rational-cycle theorem, but the first
weighted-loss and minimum-root early-mass filters did not collapse sampled
survivors into an AB / upper-mechanical language.

The later AB-neighborhood weighting pass sharpens this warning.  In small
weight-preserving Hamming shells around AB, residual-positive rearrangements
are real and structured: they are low weighted-loss, low-prefix-deficit
survivors.  But the separating coordinate is not raw Hamming distance, direct
rooted transport, or local arc profile alone.  The compact global signal is
low-$\rho$ rank displacement.  This makes the weighted-move work a useful
local diagnostic for rooted word/cylinder structure, not a standalone
cycle-bound route.

The latest integer-cylinder work adds the closure-scale version of the same
warning.  Named Haar-rooted cylinders are useful empirical supply strata, but
they are not a unique symbolic mechanism for the low-loss/high-floor tail:
root-visible matched controls can support comparable dangerous tails.  The
more robust obstruction is recurrence-backed scale/cap structure.  Sampled
dangerous cohorts have small candidate minimum scale and only a few bits of
profile slack, so imposing even a modest gap from rational candidate scale
collapses the available $\Xi/R$ correction budget.  This points to a
candidate-minimum/profile-slack envelope plus finite-integrality cutoff as the
current bridge from rational fixed-row geometry back toward integer cycles.

The next active survey therefore compares several sequence coordinate systems
instead of extending one rational frontier:

- local-minimum blocks $(k_i,\ell_i)$ and m-cycle statistics;
- Diophantine row data and integer trajectory row supply;
- cyclic floors and weighted reciprocal-prefix diagnostics;
- cyclic residues and divisibility when a rational word is filtered back toward
  an integer orbit;
- generalized-map and $Q_{\text{odd}}$ contrasts.

This has a direct relation to the Hercher / Simons line.  Their bounds stay in
the positive-integer class, where local minima, verified-range thresholds,
reciprocal block estimates, and congruence information still constrain the
objects.  In $Q_{\text{odd}}$, every parity word has a rational cycle
coordinate, so many integer exclusions have been relaxed away.  Rational data
may still help by giving block-coordinate extremals, residue contrasts, or
negative controls, but it is not itself an m-cycle admissibility theorem.

## Candidate Bridges

Several abstractions look worth keeping in view because they produce finite
experiments:

- **Cyclic quotient characters.** Treat $\rho$ as evaluation of a cokernel
  character. This is already concrete and implemented.
- **Obstruction profiles.** Study $\gcd(D,\rho)$ across necklaces and compare
  with random elements of $\mathbb{Z}/D\mathbb{Z}$.
- **Shifted-rho cascade.** Use the dyadic affine recursion for
  $(2^{n+3}-\rho)/3^u$ as a numerator-side model, then condition back to fixed
  rows where it is exactly equivalent to rooted $\rho$ order.
- **Cyclic-root switching.** Rooted swap monotonicity does not directly control
  $\min_k \rho_k(b)$ because the minimizing rotation can change.  Track local
  swaps at the level of the full $\rho$ vector.  The current root-switch
  formula reduces each adjacent swap to a gap-plus-shock calculation:
  $\rho_{\min}(b')-\rho_{\min}(b)=\min_s((\rho_s(b)-\rho_{\min}(b))+\Delta_s)$.
  The exceptional shock occurs only at the rotation where the swapped adjacent
  pair crosses the root boundary.  Current experiments suggest the stronger
  local-to-global route: every non-Christoffel necklace has an improving
  adjacent swap for $\rho_{\min}$, so repeated improvement flows to the
  Christoffel / high-cycle necklace.
- **Floor-envelope endpoint.** The fixed-row high endpoint does not require
  the local-switch proof.  In zero-gap coordinates, a centered-walk cut gives a
  root with prefix counts at most $\lfloor tz/u\rfloor$, yielding the sharp
  envelope
  $\rho_{\min}\le\sum_t2^{t+\lfloor tz/u\rfloor}3^{u-1-t}$, attained by the
  lower mechanical / Christoffel gap word.
- **Generalized `mx+d` closure.** Use `d_min(b;m)` to turn near misses into real
  cycles in nearby maps.
- **Run-block matrix bridge.** Compare the bit-level cyclic quotient normal
  form with the Hercher / Simons rise-fall matrix systems.  The possible
  object is a block-variable expression for $\rho-Dx$, $\gcd(D,\rho)$, or
  $D\mid\rho_k$ that retains the integer-native local-minimum inequalities.
- **Transfer or zeta-style counts.** Count parity words weighted by drift,
  denominator, and obstruction strength.
- **Local-to-global modular covers.** Test whether congruence data modulo many
  primes or powers can produce an obstruction stronger than the single cyclic
  residue.

The standard for speculative bridges should be concrete: define the finite
object, define the invariant, and show that it distinguishes known examples or
improves an existing search.

## Current Practical Program

The active working order is maintained in `priorities.md`; the summary below
reflects the current ranking as of 2026-06-28.  All IAP proof documents now
live under `docs/research/integer-admissibility/`.

1. **IAP floor-phase and terminal-carry closure.**  The floor-phase selector
   theorem ($H_{p^*}=\varnothing$) is the most tractable L5-main special case
   and the current top-priority proof target.  All surrounding lemmas are
   proved; the remaining hard step is showing that the AB Beatty defect path
   $\eta_m^\pm$ cannot enter the signed harmful window, via boundary-branch
   repulsion within bounded q-span (Lemma F via symbolic finite-state descent).
   Working ledger: `integer-admissibility/floor-phase-selector-work.md`,
   `integer-admissibility/terminal-carry-rigidity-proof-work.md`.
2. **D3/L5B theorem lift.**  Local no-shield lemma is proved; remaining debt
   is a scope audit (theorem-scope suffix $N-B\ge2$, exact indexing, no
   singleton leakage).  See `integer-admissibility/l1b-work.md` §1.4.
3. **Tail/cap certification with integer-supply strata.**  Use
   `integer-supply/integer-tree-cylinder-program.md` as the active theorem candidate.  The
   immediate target is a certified scale/cap optimizer for high-floor /
   low-loss fixed-row words.  Pair the resulting envelope with finite
   minimum/integrality checks.  See `ab-minimax/ab-h2-large-row-deficit-proof.md`.
4. **Shifted-$\rho$ dyadic recurrence / Haar cascade.**  Formalize the exact
   affine recursion, martingale normalization, Haar/Walsh scale recurrences,
   and fixed-row moment dynamic programs.  The characteristic-function-to-
   modular-density bridge ($\Pr(D\mid\rho)$ via $\hat\mu$) is an active
   sub-direction; CF probe results are negative so far except the AP-singleton
   exact formula.
5. **Step 3 closure-cocycle proof sequence.**  The integer-contact thread has
   a sharper proof-sequence successor in
   `integer-admissibility/step3-closure-cocycle-proof-sequence.md`.
   Prioritize the foundational lemma sequence and AB-perturbation barrier
   before returning to broad data scans.
6. **Torus cycle closure equation.**  Promote from visualization track to
   concrete analytic thread.  Add $\Xi$, $R$, and torus address $\theta(b)$
   columns to the cross-domain dashboard; run Experiments 1–3 in
   `torus-analytic/torus-cycle-closure-equation.md`.
7. **Negative integer-admissibility overlay.**  Frame Hercher / Knight /
   divisibility probes as evidence that word shape does not strongly condition
   $D\mid\rho$.  A useful future target is a negative/equidistribution theorem
   for $\rho\bmod D$ over structured word classes.
8. **Integer-supply cross-domain dashboard.**  Maintain the scored
   forward-terminal dashboard in `integer-supply/integer-supply-cross-domain-program.md`;
   use it in service of the cylinder program.
9. **Block-level residual and cycle-condition sharpening.**  Parked unless
   driven by a concrete metric or negative theorem.
10. **Symbolic power cosets as algebraic support.**  Supporting and
    formula-driven; feed the Hercher-$\rho$ bridge rather than a separate
    cleanup sink.
11. **Generalized `mx+d` extensions.**  Active structure-mining and legitimate
    generalized-Collatz project.  Use `generalized-cycles/generalized-cycle-row-guided-hits.md`
    and related tools.
12. **Direct $Q_{\text{odd}}$ boundedness.**  Parked as a negative/clarifying
    result.  Reuse fixed-fiber recurrences and denominator facts as background
    only.

The cyclic matrix theorem and AB minimax theorem remain infrastructure and
rational baselines throughout.  The lesson from modern Diophantine geometry
still applies: if Collatz is tractable by large machinery, the missing object
is probably not the integer recurrence itself but a richer structure that makes
the `D` and $\rho$ interaction rigid.
