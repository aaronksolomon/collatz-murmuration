# Q-Odd And Cyclic Quotient Status

## Current Reading

The recent work makes $Q_{\text{odd}}$ and the cyclic quotient picture useful
as infrastructure, but weak as the active route to a stronger integer
cycle-length bound.

For a cyclic parity word $b$ of length $n$ and odd count $u$, the rational
cycle coordinate is

```math
x_k(b)=\frac{\rho_k(b)}{D(n,u)},
\qquad
D(n,u)=2^n-3^u.
```

The sparse cyclic matrix / Smith normal form result says the lattice
obstruction is cyclic:

```math
\mathbb{Z}^n/A_b\mathbb{Z}^n
  \cong
  \mathbb{Z}/|D(n,u)|\mathbb{Z}.
```

Thus the integer cycle condition for a fixed word is exactly the finite
divisibility condition

```math
D(n,u)\mid \rho_k(b),
```

with rotations living in the same cyclic quotient.  This is a clean normal
form.  It collapses the obstruction space, but it does not by itself explain
why integer cycles are absent.

## What Was Learned

The main novelty is not a new bound.  It is a sharper separation of roles.

1. **Rational closure is too permissive.** Every parity word has a rational
   cycle point in $Q_{\text{odd}}$.  Many integer-hostile words therefore look
   perfectly natural in the rational ambient space.
2. **The quotient is simple, but $\rho$ is still wild.** The obstruction group
   is just $\mathbb{Z}/D\mathbb{Z}$, yet the special residue family
   $\rho_k(b)$ does not become visibly rigid under the first block, floor, or
   high-floor filters.
3. **High rational floor and cokernel absorption compete more than they align.**
   Exact rows, sampled rows, and Pareto probes did not show that near-AB floor
   reliably predicts large $\gcd(D,\rho)$.
4. **Integer near-return windows are mostly row-supplied.** Good integer
   near-returns are strongly controlled by the row quality
   $|2^n-3^u|$, but the supplied words do not automatically carry high rational
   floor or large denominator absorption.
5. **Hercher / Simons force lives in the integer class.** The first
   Hercher-adjacent profiler suggests that positive integer near-return
   windows have block coordinates that are meaningful from the m-cycle side.
   That signal is not visible from $Q_{\text{odd}}$ closure alone.
6. **Generalized `mx+d` cycles are useful controls.** In the factor-rich
   `5x+d` row $(14,6)$, prime-level absorption is close to a random residue
   baseline, but the low-offset words form a thin one-swap subgraph.  This is a
   good comparison object, not direct evidence for an ordinary `3x+1` bound.
7. **Low-offset fibers do not track the current word-geometry statistics.**
   For the generalized accelerated map with odd multiplier $m$ and offset $q$,
   a cyclic word $b$ closes at

```math
x
=
\frac{q\rho_m(b)}{2^n-m^u}.
```

   Therefore the least positive offset fiber admitting that word is

```math
q_0(b;m)
=
\frac{|2^n-m^u|}
       {\gcd(|2^n-m^u|,\rho_m(b))}.
```

   The first exact rows and controls in
   `tools/probe_generalized_fiber_divisibility.py` recover the known `3x-1`
   cycles as $q_0=1$ cases, but show weak, row-dependent, and sign-changing
   correlations between absorbed denominator bits and the current structural
   features: $\rho_{\min}$ ratio, effective block diffuseness, local-minimum
   count, and max runs.  Some small rows have coincidences where low $q_0$
   aligns with high-$R$ structure, but nearby rows break the pattern.

## Negative Findings To Preserve

The current evidence argues against several tempting active programs:

- direct probing of unrestricted residues in $\mathbb{Z}/D\mathbb{Z}$ as a
  cycle-length limiter;
- treating high $Q_{\text{odd}}$ floor as a proxy for integer admissibility;
- expecting AB-like rational extremality to collapse the integer survivor
  space without an additional arithmetic constraint;
- using local mutation around low-offset generalized closures as a broad search
  strategy.
- treating generalized low-$q_0$ fibers as structurally predictable from
  $\rho$-height, Hercher block diffuseness, or simple run statistics alone.

These are useful negative controls.  They tell us where not to spend the next
long search cycle.

## What Remains Open

The important unresolved object is the **residual geometry of integer
realization**.  If an integer trajectory supplies a start value $x$ for word
$b$, the affine return residual is

```math
T_b(x)-x
  =
  \frac{\rho(b)-D(n,u)x}{2^n}.
```

The rational fixed point $\rho(b)/D(n,u)$ exists automatically, but integer
dynamics restricts which cylinders and start values can come close to it.  That
restriction is not yet understood from the $Q_{\text{odd}}$ side.

The remaining plausible uses of $Q_{\text{odd}}$ are therefore bounded:

- as a normal form for exact finite residue questions;
- as a negative-control space for candidate integer statistics;
- as a source of small exact rows and generalized-map comparison examples;
- as a language for residual formulas that can be carried back to integer
  trajectory windows.

## Matrix Bridge To Hercher / Simons

One restart thread is still worth preserving.  The bit-level cyclic matrix and
the Hercher / Simons rise-fall matrix systems are not competing ideas; they are
matrix formulations in different coordinates.

The bit-level system gives the relaxed normal form:

```text
fixed parity word -> cyclic quotient -> one residue modulo D
```

The Hercher / Simons systems compress the word into rise and fall blocks around
local minima:

```math
1^{k_1}0^{\ell_1}\cdots 1^{k_m}0^{\ell_m}.
```

That coarser coordinate system keeps the positive-integer m-cycle data that
$Q_{\text{odd}}$ releases: local minima, reciprocal descent estimates,
verified lower thresholds, sign/positivity, and congruence constraints.

The possible bridge is to rewrite the residual and cyclic quotient quantities
in these block variables:

```math
\rho(b)-D(n,u)x,
\qquad
\gcd(D(n,u),\rho(b)),
\qquad
D(n,u)\mid \rho_k(b).
```

If this route has value, it is likely because a run-block matrix constraint and
the bit-level cyclic quotient are jointly restrictive.  The SNF result says
there is no hidden high-rank bit-level lattice obstruction; the Hercher /
Simons work suggests that the lost information is instead in the integer-native
block inequalities.

The first setup tool is `tools/profile_run_block_bridge.py`.  It composes the
block maps

```math
1^{k_i}0^{\ell_i}
```

between local minima and verifies that the block-level affine map reproduces
the bit-level cycle map

```math
x\mapsto \frac{3^u x+\rho(b)}{2^n}.
```

It also decomposes $\rho(b)$ into one contribution per rise/fall block.  The
first exact row `(20,12)` confirms the bridge and gives a warning: high rational
floor does not simply vanish at larger local-minimum count.  The best exact
floor in that row occurs near `m=7/8`, not at the smallest `m`.  A sampled
dangerous row `(317,200)` shows many high-`m` random words, but their AB-relative
floor remains low.  So this bridge is correctly aimed at Hercher-style
integer block inequalities and residual realization, not at a simple
"large `m` implies low rational floor" rule.

The same tool now reports parity-cylinder carry-back fields beside the block
decomposition: fixed-point bit scale, nearest realizing cylinder start scale,
cylinder gap, and residual scale

```math
\log_2 \frac{|\rho(b)-D(n,u)x|}{2^n}.
```

On sampled row `(317,200)`, the typical pattern is stark: rational fixed points
sit near tens of bits, while the nearest integer starts realizing the same
parity word sit near the full `317`-bit cylinder scale.  The residual density
after dividing by `2^n` remains around the denominator scale.  This is the
block-coordinate version of the earlier carry-back finding: finite words are
always integer-realizable, but usually very far from their rational fixed
points.

The follow-up queue for this bridge is now separated into
`../hercher/hercher-qodd-bridge-directions.md`.  The immediate emphasis there is
block-root residual profiling, primewise block-term cancellation, rational
Hercher-style reciprocal loads, and comparison with explicit local-minimum
matrix invariants.

## Practical Status

This thread should be considered **parked as the main cycle-bound route**.
Future work should start from integer admissibility, Hercher / Simons-style
block constraints, or a new external analytic object.  The $Q_{\text{odd}}$
machinery should be reused when it supplies exact coordinates or a clean
comparison, not widened into another broad residue search.

The noncyclic boundedness follow-up in `qodd-boundedness-recurrence.md` makes
this conclusion sharper.  Reduced $Q_{\text{odd}}$ trajectories lose only
powers of $3$ from their denominators; after that finite transient, each orbit
is a fixed-denominator numerator system

```text
p -> p/2
p -> (3p+q)/2.
```

Thus rational boundedness is not an easier enlargement of the integer problem.
It is a family of integer-offset Collatz problems containing the ordinary
`q=1` fiber.  The useful remaining content is the exact language it gives for
parity cylinders, residuals, and block recurrences.  For integer-admissibility
overlays, the useful translation is the Hercher-$\rho$ bridge: carry $\rho$
structure, including the local-ladder conjecture when useful, into
integer-native rise/fall block constraints.

The generalized fiber-divisibility probe sharpens the same conclusion.  For
fixed $(m,n,u)$, every word has an exactly computable least offset $q_0$, so
generalized `mx+q` cycles are easy to generate as controls.  The hard reverse
problem is fixed $q$: which words have $q_0\mid q$?  Current evidence says that
this is still a denominator-residue problem, not a consequence of the known
$\rho$ recurrence geometry.  Keep these probes as negative controls and
comparison examples unless a new residue/equidistribution statistic appears.
