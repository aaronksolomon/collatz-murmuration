# Q-Odd Boundedness Recurrence

Date: 2026-05-28

This note sharpens the current $Q_{\text{odd}}$ boundedness thread.  The main
point is that denominator dynamics is much simpler than the parity-word
geometry.  After a finite transient removing powers of $3$, every
$Q_{\text{odd}}$ orbit lives in a fixed odd-denominator fiber.  That fiber is
an integer numerator system with offset equal to the denominator.

## Fixed-Denominator Fiber

For a reduced rational $x=p/q$ with $q$ odd, the accelerated map is

```math
C(p/q)=
\begin{cases}
p/(2q), & p\equiv0\pmod2,\\
(3p+q)/(2q), & p\equiv1\pmod2.
\end{cases}
```

Reduction changes the denominator by

```math
q(C(x))=
\begin{cases}
q, & p\equiv0\pmod2,\\
q/\gcd(q,3), & p\equiv1\pmod2.
\end{cases}
```

More generally, for a parity word $b$ with $u$ one-bits,

```math
q(T_b(x))=\frac{q}{\gcd(q,3^u)}.
```

Thus only the $3$-part of the denominator can disappear.  If
$q_0=q/3^{v_3(q)}$, then after $v_3(q)$ odd steps the denominator is $q_0$ and
stays fixed forever.

On a stable fiber with $\gcd(q,3)=1$, the numerator evolves by

```math
p\mapsto
\begin{cases}
p/2, & p\equiv0\pmod2,\\
(3p+q)/2, & p\equiv1\pmod2.
\end{cases}
```

So $Q_{\text{odd}}$ boundedness reduces, after a finite transient, to
boundedness of the family of integer offset maps $3p+q$ on coprime numerators.
The ordinary integer Collatz problem is the $q=1$ fiber.

## Prefix Affine Form

For a word $b$ of length $n$, odd count $u$, and cyclic numerator
$\rho(b)$, the fixed-$q$ numerator map is

```math
p_n=\frac{3^u p_0+q\rho(b)}{2^n}.
```

Equivalently, at the rational level,

```math
x_n=A_nx_0+R_n,
\qquad
A_n=\frac{3^u}{2^n},
\qquad
R_n=\frac{\rho(b)}{2^n}.
```

The normalized additive forcing obeys the exact recurrence

```math
R_{n+1}=
\begin{cases}
R_n/2, & b_{n+1}=0,\\
3R_n/2+1/2, & b_{n+1}=1.
\end{cases}
```

This says the recurrence/cascade analysis of $\rho$ is directly relevant to
finite prefixes, but only after imposing parity-cylinder self-consistency.  The
high-$\rho$ symbolic tail alone is not enough; an actual orbit must realize the
corresponding parity cylinder in its fixed denominator fiber.

## Parity Cylinders In A $q$-Fiber

Let $r_b$ be the ordinary integer parity-cylinder residue modulo $2^n$ for the
word $b$.  A numerator $p$ in denominator fiber $q$ realizes the same word
exactly when

```math
p\equiv q r_b \pmod {2^n}.
```

So every finite word is populated in every odd denominator fiber.  This is the
precise sense in which the recurrence gives **all integer numerator fibers**:
for every finite word and every stable odd denominator $q$, there are infinitely
many integer numerators $p$ whose orbit realizes that word.

This should not be confused with cyclic integrality.  Finite-word realization
only says that an actual orbit can pass through the word's parity cylinder.
It does not say the word closes.

Let $e_b$ be the integer endpoint after applying $b$ to the integer cylinder
residue $r_b$.  Then the whole $q$-fiber cylinder can be parametrized by

```math
p_t=q r_b+2^n t,
```

and the endpoint is

```math
T_b(p_t/q)=e_b+\frac{3^u t}{q}.
```

The one-block displacement is therefore

```math
T_b(p_t/q)-p_t/q
  =
e_b-r_b-\frac{(2^n-3^u)t}{q}.
```

The near-return center in the cylinder is

```math
t_*=\frac{q(e_b-r_b)}{2^n-3^u}.
```

Thus noncyclic near returns are controlled by how well $t_*$ is approximated
by admissible integer lifts.  Exact rational cycles in denominator fiber $q$
occur when

```math
2^n-3^u \mid q\rho(b),
```

with the reduced cycle denominator dividing $q$.

For a reduced cycle whose denominator is exactly $q$, this implies
$q\mid 2^n-3^u$.  Thus exact cycles in a fixed denominator fiber are tied to
the same near-critical row arithmetic that controls cyclic denominators; the
fiber denominator selects rows where it can appear.

In particular:

- **noncyclic fiber integrality:** $p\equiv q r_b\pmod {2^n}$; every finite word
  has infinitely many integer numerator starts in every stable $q$ fiber;
- **cyclic closure in a $q$ fiber:** $2^n-3^u\mid q\rho(b)$; this is much
  narrower and asks whether the word's rational fixed point is compatible with
  the fiber;
- **ordinary integer cycle closure:** $q=1$, so $D(n,u)=2^n-3^u\mid\rho(b)$.

The divisibility-tree probes in `../rho-cascade/rho-divisibility-tree-probe.md` concern only
the last, cyclic, $q=1$ closure condition.  They do not contradict the
parity-cylinder fact that all finite words are realized along integer
numerator orbits.

## Block Recurrence

For a rise/fall block $1^k0^\ell$, the numerator recurrence in a stable
denominator fiber is

```math
p_{i+1}
 =
\frac{3^k p_i+q(3^k-2^k)}{2^{k+\ell}}.
```

This is the cleanest bridge from $Q_{\text{odd}}$ boundedness back to
Hercher/Simons-style local-minimum variables.  The same block equations apply,
but with an offset scaled by $q$.  Any integer-native ordering, positivity,
spacing, or reciprocal-load constraint can therefore be re-tested fiberwise.

## First Experimental Reading

The helper `tools/probe_qodd_boundedness.py` records the current probes.

Denominator traces confirm the theory:

- `11/45` has denominators `45, 15, 5, 5, ...`;
- denominators coprime to $3$, such as $5$, $25$, and $35$, persist forever;
- denominators that are powers of $3$ eventually collapse to the integer
  fiber.

Prefix-cylinder profiles show exact denominator-specific rational cycles.  For
the word `110101101011010`, the $q=5$ fiber has an exact cycle:

```text
q=5, best start=23, best end=23.
```

The same word in nearby fibers is far from its fixed point in the actual
parity cylinder and descends over the block:

```text
q=7,  best start=19693, best end=11842;
q=53, best start=13351, best end=8117.
```

A prefix scan over small starts is dominated by exact rational cycles when
cycles are present.  This is benign for boundedness but important for
diagnostics: perfect prefix returns often mean the scan has found a repeated
rational cycle, not a new nonperiodic mechanism.

Excursion scans over stable fibers show large but finite leads, much like the
ordinary integer map.  For example, with starts below `50000` and denominators
in a small test set, the largest observed transient was:

```text
q=73, start=32695, drop after 183 steps, max/start about 25653.
```

These leads appear to be ordinary positive numerator excursions in the
$3p+q$ fiber.  Denominator dynamics is not the source of the length; the length
comes from the same drift/forcing balance as integer Collatz, with the offset
$q$ changing the low-height arithmetic and cycle basins.

A smaller induction-style scan over starts below `10000` found no open cases
within `10000` steps for the tested stable denominators
`1, 5, 7, 11, 13, 17, 23, 53, 71, 73`.  Every sampled start either dropped
below its starting numerator or entered a detected cycle.  This is not evidence
for a theorem at scale, but it is the right boundedness diagnostic: for each
fiber, prove or disprove that every positive numerator either enters a known
cycle or returns below its starting value.

## Research Consequences

1. $Q_{\text{odd}}$ boundedness is at least as hard as integer Collatz because
   the $q=1$ fiber is included.
2. Denominator interaction is not a growth engine.  It is a finite transient
   followed by a fixed-offset numerator problem.
3. Generalized `3x+d` maps are not merely analogies; each stable denominator
   fiber is exactly a `3x+q` numerator system.
4. The useful recurrence target is now precise: study prefix drift
   $3^u/2^n$, additive forcing $q\rho/2^n$, and parity-cylinder distance
   together inside fixed $q$ fibers.
5. The next hard experiment should separate exact rational-cycle basins from
   nonperiodic long leads, then ask whether large leads have predictable
   prefix-cylinder or block-recurrence signatures.

## Current Take And Next Use

This is mostly a negative result for direct boundedness work.  Passing from
integers to $Q_{\text{odd}}$ does not open a smoother or lower-dimensional
space where boundedness looks easier.  It expands the problem into a family of
integer offset maps, including ordinary Collatz as the $q=1$ fiber.

The positive residue is structural:

- denominator evolution is now understood and can be removed from the mystery;
- parity-cylinder self-consistency has an exact $q$-fiber formula;
- the prefix affine forcing $q\rho/2^n$ and block recurrence can be written in
  Hercher / Simons variables;
- exact rational cycles in a fiber are tied to row arithmetic
  $q\mid 2^n-3^u$.

Therefore the next active use is not global $Q_{\text{odd}}$ boundedness.  It
is the **Hercher-$\rho$ bridge**: assume the local-ladder theorem as a working
conjecture, use it as a model for fixed-row high-$\rho_{\min}$ structure, and
test whether that structure survives the integer-admissibility filters coming
from local minima, rise/fall blocks, reciprocal-load estimates, parity
cylinders, and residual equations.  If this bridge exposes real leverage, the
local-ladder proof becomes worth closing.
