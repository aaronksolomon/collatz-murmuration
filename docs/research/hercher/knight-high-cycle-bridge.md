# Knight High-Cycle Bridge

## Purpose

Kevin Knight's 2026 paper "Collatz high cycles do not exist" is now the closest
external reference point for the project's fixed-row high-$\rho$ geometry.  It
should be treated as a guardrail for the Hercher-$\rho$ bridge: the exact
balanced/high-cycle frontier is known nearby literature, while the open
project question is how integer-admissible or integer-near-return words depart
from that frontier.

Primary reference:

- Kevin Knight, "Collatz high cycles do not exist," *Discrete Mathematics*
  349(3), 2026, Article 114812,
  <https://www.sciencedirect.com/science/article/pii/S0012365X25004200>.

Local research copy:
`working_data/references/knight-collatz-high-cycles.pdf`.

## Mapping To Project Notation

Knight works with the accelerated Collatz map

```math
T(n)=
\begin{cases}
(3n+1)/2, & n\text{ odd},\\
n/2, & n\text{ even}.
\end{cases}
```

A parity vector $v$ of length $k$ with $x$ odd entries determines a rational
cycle member.  In this repository's notation, this is the cyclic coordinate

```math
f(v)
=
\frac{\rho(v)}{2^k-3^x}.
```

For each fixed row $(k,x)$, Knight considers the smallest member of each
rational cycle and distinguishes two extremal cycles:

- the **circuit**, containing the lowest such smallest member;
- the **high cycle**, containing the highest such smallest member.

The high-cycle parity vector has ones at positions

```math
\left\lfloor \frac{k}{x}i\right\rfloor,
\qquad 0\le i<x,
```

for coprime $k,x$ with positive denominator $2^k-3^x>0$.  This is the upper
Christoffel word.  For example:

```text
(k,x)=(8,5):   11011010
(k,x)=(21,13): 110110101101101011010
```

This matches the project's AB / balanced-word frontier: it is the fixed-row
maximizer for the high rational cycle coordinate, equivalently the top
$\rho_{\min}$ / floor boundary in the current notes.

## Main Structural Content

The paper proves that nontrivial rational high cycles are not positive integer
cycles.  This complements Steiner's no-circuit result: the low and high
fixed-row rational extremal cycles are both integer-hostile, except for the
trivial cycle.

The proof uses Christoffel-word structure, especially that the reverse of the
upper Christoffel word is a rotation of the same word.  For an actual positive
integer cycle, all cycle members would be integers, so the high-cycle word and
its reversed/rotated root impose simultaneous integer constraints.  Knight's
argument shows that those constraints cannot hold for a nontrivial high cycle.

### Exact proof anatomy

Knight's no-integer theorem is not a bound with positive slack. For an
aperiodic upper Christoffel word, write

```math
v_h=1c0,
\qquad
v_h^R=0c1,
```

where $c$ is the common central word. Knight obtains

```math
f(v_h)=\frac{2g(c)+3^{x-1}}{2^k-3^x},
\qquad
f(v_h^R)=\frac{6g(c)+2^{k-1}}{2^k-3^x}.
```

If both cycle members were integers, then so would be

```math
3f(v_h)-f(v_h^R)+1
=\frac{2^{k-1}}{2^k-3^x}.
```

The denominator is odd and greater than one, so it cannot divide the power of
two. This exact reversal cancellation is Theorem 5.4's contradiction.

The paper's bounds occur earlier and play a different role. Theorem 4.9,
imported from Halbeisen and Hungerbühler for
$k=\lceil x\log_2 3\rceil$, bounds the size of the high-cycle member. Remark
4.8 uses high-cycle maximality and a verified finite range to illustrate a
lower bound on the number of odd members in any hypothetical cycle. Neither
result supplies a margin in the proof of Theorem 5.4. The paper explicitly
emphasizes that the high-cycle nonintegrality proof requires no deep lower
bound on $2^k-3^x$.

For the singleton program, the high-cycle upper bound transfers automatically
because the Christoffel floor is the fixed-row maximum; it gives no new
one-defect exclusion. The high-cycle lower bound does not transfer merely from
maximality, while R36 supplies the relevant replacement by showing that the
singleton floor remains within relative $O(1/u)$ of the mechanical floor near
criticality. Together these are size orientation, not an integer barrier.

### Exact singleton variation

For a legal singleton adjacent to the Christoffel word, retain Knight's
reverse rotation $q=x^{-1}\pmod k$. The singleton changes the numerator by one
negative $2$-$3$ monomial at each of the original and reverse-aligned roots.
In the notation of constrained-$\rho$ result R37,

```math
3\rho(s_p)-\rho(s_p^{(q)})+D
=2^{k-1}-3E_0+E_q.
```

Thus singleton integer admissibility requires

```math
D\mid2^{k-1}-3E_0+E_q.
```

The pure power-of-two contradiction does not survive the first adjacent
defect. What survives is a sparse three-monomial modular residual. Any
near-Knight singleton extension must exclude that congruence or combine it
with another cylinder/contact condition; comparing an unspecified positive
"Knight margin" with the Green correction is not faithful to the published
proof.

R38 further normalizes this residual. For $qu-kn=1$, put
$\gamma=2^q3^{-k}\pmod D$. Then $\gamma^u=2$ and $\gamma^n=3$ modulo $D$.
The reverse-aligned defect discrepancy is

```math
\delta_q=\delta+1-n,
\qquad
\delta=pz\bmod u,
```

and legal singleton phases correspond exactly to $1\le\delta<z$. The
three-monomial condition is therefore equivalent to the one-variable
necessary congruence

```math
\gamma^{\delta+1}-\gamma+1\equiv0\pmod D.
```

This is the current Knight-facing algebraic target.

The first boundary family is now closed. For $\delta=1$, the polynomial is
$\Phi_6(\gamma)=0$. It forces every prime divisor of $D$ to divide
$\gcd(2^6-1,3^6-1)=7$, hence $D=7^a$. The denominator equation modulo $3$
forces $n$ even, while the two roots of $\Phi_6$ modulo $7$ and the identities
$\gamma^u=2$, $\gamma^n=3$ force $n\equiv1$ or $5\pmod6$. R40 records the
resulting complete infinite exclusion.

Important distinction for this project:

```text
Knight excludes the exact high-cycle frontier.
The Hercher-rho bridge asks what happens near that frontier
under integer near-return and m-cycle admissibility filters.
```

## Consequences For Current Work

1. **Do not claim novelty for the balanced frontier.**  The upper Christoffel /
   high-cycle identification is known and directly relevant.

2. **Use the high cycle as a boundary condition.**  The local-ladder conjecture
   and dyadic $\rho$ cascade organize the same numerator side, but should be
   positioned as neighborhood/defect geometry around a known Christoffel
   frontier.

3. **Focus novelty on carry-back and near-frontier behavior.**  The possible
   contribution is not "the high word is balanced"; it is whether positive
   integer near-return windows or Hercher-admissible m-cycle profiles leave the
   high-$\rho$ frontier by a measurable mechanism.

4. **Reverse/rotation symmetry is a useful diagnostic.**  For exact Christoffel
   high cycles, reversal is a rotation.  Near the frontier, it may be useful to
   measure how reversal and local transfers change:

   - $\rho_{\min}$ and floor ratio;
   - block-term concentration;
   - max one-run and max zero-run;
   - parity-cylinder residuals at the word and reverse roots;
   - distance from the upper Christoffel word in gap-vector or transfer
     coordinates.

5. **Hercher remains the integer-admissibility layer.**  Knight rules out the
   exact rational high cycle as an integer cycle, but Hercher / Simons--de Weger
   constraints are still the relevant machinery for broad positive-integer
   m-cycle exclusion: local minima, reciprocal sums, verified thresholds, and
   block growth.

## Current Experimental Read

The first Hercher-$\rho$ bridge probes compare saved integer near-return windows
with random fixed-row words.

Unconditioned ranking:

```text
row (65,41):  integer windows sit near the high-rho frontier;
row (149,94): integer windows are still high, but less extreme;
row (233,147): mixed;
row (317,200): the saved witness is low-floor globally.
```

Conditioning on comparable $m$, max one-run, max zero-run, and largest
block-term share changes the read:

```text
row (317,200): low globally, but ordinary among similar block-profile peers.
```

So the first structural signal is not an unexplained floor penalty.  It is that
integer near-return windows may select block profiles with long rise runs and
concentrated $\rho$ mass, and those visible block features already lower the
floor relative to the Christoffel frontier.

## Next Experiments

1. **Neutral enrichment test.**  Compare block-profile percentiles for integer
   windows from AB-targeted, positive-row, and unrestricted searches.  Ask
   whether long rise runs and concentrated block terms persist under less
   biased search protocols.

2. **Christoffel-distance panel.**  For each saved integer window, compute
   distance from the upper Christoffel word using:

   - Hamming distance to the row's Christoffel word;
   - gap-vector transfer distance;
   - discrepancy range;
   - local-ladder transfer depth, if available.

3. **Reverse-root residual panel.**  Compare parity-cylinder residuals for a
   word and its reverse.  The exact high-cycle proof uses reversal/rotation
   structure; a near-frontier analogue may expose how integer windows break the
   Christoffel symmetry.

4. **Hercher block overlay.**  Attach Hercher-facing fields to the above:
   reciprocal load, max $k_i$, max $\ell_i$, local-minimum count $m$, and
   block-term share.  The useful target is a visible path:

```text
integer admissibility
=> long-rise / concentrated-rho block profile
=> departure from high-rho Christoffel frontier.
```

## Closing Christoffel/Reverse Probe

The helper `tools/probe_knight_near_frontier.py` now runs the Knight-facing
diagnostics directly on saved integer near-return windows.  For each window it
records:

- cyclic Hamming distance to the upper Christoffel / high-cycle word;
- cyclic Hamming distance between the word and its reversal;
- nearest-cylinder return bits for the word and for the reversed word;
- sampled fixed-row percentiles for those quantities.

This was meant to test whether Knight's exact high-cycle obstruction has a
visible near-frontier analogue in the saved integer windows.

Representative output:

```text
row (65,41), AB-targeted windows:
  Christoffel-distance share median 0.354, percentile median 0.588;
  reverse-distance share median 0.277, percentile median 0.718;
  forward/reverse return bits both 6.439.

row (233,147), AB-targeted windows:
  Christoffel-distance share median 0.403, percentile median 0.428;
  reverse-distance share median 0.343, percentile median 0.532;
  forward/reverse return bits both 7.095.

row (317,200), saved AB-targeted witness:
  Christoffel-distance share 0.391, percentile 0.100;
  reverse-distance share 0.379, percentile 0.978;
  forward/reverse return bits both 7.584.
```

The first pass understated a small signal.  The raw distances are mixed, but a
more useful diagnostic is the same-row percentile contrast:

```text
reverse-distance percentile - Christoffel-distance percentile.
```

This asks whether a window is unusually close to the high-cycle word while
also unusually far from reversal, relative to random words in the same row.

AB-targeted saved windows show this contrast in a few cases:

```text
row (65,41):  one window has Christoffel pct 0.040, reverse pct 0.950;
row (149,94): one window has Christoffel pct 0.010, reverse pct 0.770;
row (233,147): one window has Christoffel pct 0.220, reverse pct 1.000;
row (317,200): saved witness has Christoffel pct 0.090, reverse pct 0.980.
```

Within AB-targeted cohorts, floor also weakly aligns with this contrast:

```text
row (65,41):  corr(floor, Christoffel distance) = -0.439,
              corr(floor, reverse-Christoffel raw gap) = 0.403;
row (149,94): corr(floor, Christoffel distance) = -0.191,
              corr(floor, reverse-Christoffel raw gap) = 0.330;
row (233,147): corr(floor, Christoffel distance) = -0.453,
              corr(floor, reverse-Christoffel raw gap) = 0.512.
```

Adding Hercher block fields sharpens the description:

```text
row (65,41):  corr(contrast, floor)=0.348,
              corr(contrast, largest block-term share)=-0.362;
row (149,94): corr(contrast, floor)=0.341,
              corr(contrast, largest block-term share)=-0.392;
row (233,147): corr(contrast, floor)=0.528,
              corr(contrast, largest block-term share)=-0.300.
```

So the possible structure is not just a long-rise artifact.  In these targeted
cohorts, high-contrast windows tend to be closer to the high-cycle frontier,
farther from reversal in percentile terms, and less dominated by one block
contribution to $\rho$.

A small exact-row check shows the Christoffel part is ordinary fixed-row
geometry, not an integer-window surprise:

```text
row (12,7):  corr(floor, Christoffel distance) = -0.418;
row (18,11): corr(floor, Christoffel distance) = -0.311;
row (20,12): corr(floor, Christoffel distance) = -0.190.
```

The reversal part is weaker in exact rows, but positive in the targeted saved
windows.  That is the intriguing remnant: some integer windows sit closer to
the high-cycle frontier than expected while breaking reversal symmetry more
than expected.

Current read after the harder push:

```text
There is a small conditional near-Knight signal, but not yet a theorem-shaped
one.
```

The windows are extreme on return quality, as expected, but the return score is
mostly row-level and not a good word discriminator in these high-scale saved
windows.  Reversing the word also does not produce a useful return asymmetry:
nearest-cylinder return bits are often equal or nearly equal.  The live signal
is therefore combinatorial rather than dynamical:

```text
near high-cycle word,
relatively far from reversal,
with distributed block numerator mass.
```

This deserves to remain open as a secondary diagnostic, especially for
AB-targeted or high-$\rho$ windows.  It is not strong enough yet to replace the
local-minimum affine program as the main Hercher-facing route.

The remaining Hercher-facing avenue is therefore not another high-cycle
distance statistic.  It is the integer-local block system: local minima,
block-transition inequalities, divisibility at each transition, and scale
forcing.  That is where positive-integer structure still exists after the
relaxed $\rho/D$ and Christoffel diagnostics have been exhausted.
