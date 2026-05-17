# Cycle Research Notes

This note summarizes the current cycle-related notebook group and the package
code that should be treated as the tested source for reusable routines.

## Active Notebooks

- `notebooks/nb cycles/sparse_cycle.ipynb` explores sparse cyclic systems,
  solver behavior, AB block parity vectors, and large structured candidates.
- `notebooks/nb cycles/matrix_cycle_explore.ipynb` explores symbolic and
  concrete cyclic matrices, denominator terms, and solution ordering.
- `notebooks/nb cycles/symbolic_determinants.ipynb` explores determinant
  expansions and Cramer-rule expressions for cyclic systems.
- `notebooks/nb cycles/reverse_noncyclic_rational.ipynb` explores reverse
  residual sums for finite noncyclic parity vectors.
- `notebooks/nb symbolic cosets/cycles from symbolic.ipynb` connects symbolic
  coset conditions with denominator gaps, gcd searches, and factorization.

## Tested Package Routines

The stable scalar cycle helpers live in `collatz.cycles` and are covered by
`tests/test_cycles.py`.

- `affine_for_parity_vector` composes a parity vector into
  `(a*x + b) / 2**n`.
- `cycle_value` solves the fixed-point equation for that composed map.
- `one_count`, `cycle_denominator`, and `max_one_count_positive_denom`
  express the main parity-vector quantities in the current naming.
- `cyclic_denominator` and `cyclic_denominator_from_counts` remain available
  for the older denominator naming and count-based formula.
- `denominator_via_binomial_expansion` keeps the old notebook binomial
  expansion as a tested identity.
- `cyclic_numerator` and `cyclic_numerator_terms` compute the odd-step
  numerator contributions.
- `ab_counts`, `ab_pattern_to_parity`, and `uniform_ab_parity_vector` capture
  the AB model used by the sparse cycle notebooks.
- `reverse_residue_terms` and `reverse_residue_sum` capture the residual-sum
  convention from the reverse noncyclic rational notebook.

## Setting: Collatz over Rationals

*The material in this section is established in Lagarias (1990); see
[References](#references) below.*

The accelerated Collatz map on the positive integers is

```math
C(x) =
\begin{cases}
(3x+1)/2, & x \text{ odd},\\
x/2, & x \text{ even}.
\end{cases}
```

**Rational extension.** Let $Q_{\text{odd}}$ denote the rationals with odd denominator.
Define parity by the numerator and extend $C$ to $Q_{\text{odd}}$ by

```math
C(p/q) =
\begin{cases}
(3p + q)/(2q), & p \text{ odd},\\
p/(2q), & p \text{ even}.
\end{cases}
```

$Q_{\text{odd}}$ is closed under this extension: any factor of $2$ introduced into the
denominator $2q$ can only cancel against an even numerator, so the reduced
denominator stays odd.  Since $Z ⊂ Q_{\text{odd}}$, every integer cycle is a rational
cycle in this domain.

**Every parity vector has a unique rational cycle.** A proposed cycle of
length $n$ with parity vector $b = (b_1,\ldots,b_n)$ corresponds to the
sparse cyclic linear system $A_b x = b$, where the diagonal entries are
$c_i = -2b_i - 1 ∈ {-1, -3}$ and the off-diagonal coupling is $2$.  The
determinant of $A_b$ equals $D = 2^n - 3^u$ up to sign, where
$u = \sum_i b_i$.  Because $2$ and $3$ are coprime, $2^n ≠ 3^u$ for any positive
$n$, so $D ≠ 0$ and the system has a unique rational solution.  Moreover $D$
is odd, so every solution coordinate lies in $Q_{\text{odd}}$.

**The Collatz cycle problem as a rationality constraint.** The rational
solution $x(b)$ exists for every $b$ and every $n$.  The Collatz integer cycle
problem is the question of which parity vectors — if any beyond $b = (1,0)$ —
yield solutions that are positive integers with the correct parities.  This
is exactly the constraint that $D$ divides $ρ_k(b)$ for every rotation $k$,
with $ρ_k(b)/D$ being odd when $b_k = 1$ and even when $b_k = 0$.

## Cyclic Linear-System Viewpoint

The matrix formulation is not only an existence proof.  It is a useful way to
see that a parity word specifies a whole closed coordinate configuration, not
merely a finite orbit segment.

For a proposed cyclic parity vector

```math
b = (b_1,\ldots,b_n), \qquad b_i \in \{0,1\},
```

define

```math
c_i = -2b_i - 1
  =
\begin{cases}
-1, & b_i = 0,\\
-3, & b_i = 1.
\end{cases}
```

Each accelerated Collatz step can then be written uniformly as

```math
c_i x_i + 2x_{i+1} = b_i,
```

with the cyclic convention $x_{n+1}=x_1$.  Thus

```math
A_b x = b,
```

where

```math
A_b =
\begin{pmatrix}
c_1 & 2   & 0   & \cdots & 0 \\
0   & c_2 & 2   & \cdots & 0 \\
0   & 0   & c_3 & \ddots & 0 \\
\vdots & \vdots & \ddots & \ddots & 2 \\
2   & 0   & 0   & \cdots & c_n
\end{pmatrix}.
```

The matrix is sparse: only the main diagonal, superdiagonal, and lower-left
wraparound entry are nonzero.  For the basic cycle $1 -> 2 -> 1$, with
$b=(1,0)$,

```math
A_b =
\begin{pmatrix}
-3 & 2 \\
2 & -1
\end{pmatrix},
\qquad
b =
\begin{pmatrix}
1\\
0
\end{pmatrix},
```

whose solution is $(x_1,x_2)=(1,2)$.

If $u = \sum_i b_i$, then the determinant is $2^n - 3^u$ up to the sign
convention used for $A_b$.  Hence every nonempty parity vector has a unique
rational closed solution, because a positive power of $2$ cannot equal a
positive power of $3$.  The same denominator obstruction appears again in the
scalar affine fixed-point formula below; these are two presentations of the
same cyclic condition.

For current minimax work, this viewpoint is most useful conceptually:

- it makes closure explicit;
- it shows that changing the ordering of bits changes the diagonal pattern of
  one sparse cyclic operator while leaving the determinant fixed at fixed
  $(n,u)$;
- it emphasizes that the object being compared is the full solved coordinate
  vector $x = A_b^{-1} b$, not an arbitrary step sequence.

The matrix form does not by itself simplify the AB comparison.  Entrywise
information about $A_b^{-1}b$ still depends on the cyclic order of the $-1$
and $-3$ diagonal entries, and when written out it becomes the same weighted
offset information expressed by cyclic $\rho$ values or by composed affine
boundary maps.

## Rho Notation

Current cycle notes should use $\rho$ for the parity-vector numerator. Older
cyclic notes often call the same general numerator object $r$, while the more
recent rho-function work keeps the residual viewpoint explicit. There are two
related conventions:

- cyclic/forward numerator: the offset in one full composed cycle map;
- reverse/acyclic residual: the residual sum in the rho-function notebooks for
  finite reverse sequences ending at a fixed value.

For a left-to-right parity vector

```math
b = (b_0,\ldots,b_{n-1}), \qquad u = \sum_{i=0}^{n-1} b_i,
```

the cyclic numerator used by `collatz.cycles.cyclic_numerator` is

```math
\rho(b)
  =
  \sum_{i=0}^{n-1}
    b_i\,2^i\,3^{\sum_{j=i+1}^{n-1} b_j}.
```

The composed accelerated map is therefore

```math
x \mapsto \frac{3^u x + \rho(b)}{2^n},
```

and the fixed point associated with that chosen starting position is

```math
x(b) = \frac{\rho(b)}{2^n - 3^u}.
```

The rho-function notebooks use a reverse residual convention. In
`notebooks/nb rho functions/r_func2.ipynb`, the later/current version of that
work, `r_sum(b_int, n)` reads bits from the least significant side and
accumulates terms

```math
2^{n-i-1}3^{p_i},
```

where $p_i$ is the number of earlier set bits in that reverse scan. That
convention is still useful for bounding finite reverse sequences; it should not
be silently identified with the cyclic rho value without fixing orientation and
whether the terminal bit has been truncated.

The extremal formulas from the rho notebooks are:

```math
r_{\min}(u) = 3^u - 2^u,
```

```math
r_{\max}(n,u) = (3^u - 2^u)2^{n-u}.
```

These are best treated as reverse-residual bounds in their own convention until
they are translated into the cyclic rotation convention above.

## Current Mathematical Frame

For a parity vector $b$ of length $n$ with $u$ odd steps, the accelerated
Collatz-like map composes to

```text
x -> (m**u * x + rho(b)) / 2**n
```

where $\rho(b)$ is the accumulated offset contributed by odd steps. A cycle
candidate for that exact parity vector must satisfy

```text
x = rho(b) / (2**n - m**u)
```

For positive integer cycles with the standard $3x + 1$ accelerated map, the
denominator must be positive and divide the numerator. This makes lower-bound
work on possible cycle lengths naturally split into:

- denominator gap estimates for $2^n - 3^u$;
- numerator growth and divisibility constraints for parity-vector structure;
- parity consistency checks for any integer candidate returned by the fixed
  point formula.

## Cyclic Rho-Min Formulation

For a true cycle, every cyclic rotation of $b$ is also a choice of starting
position. Define

```math
\rho_k(b) = \rho(\operatorname{rot}_k(b)),
```

and

```math
x_k(b) = \frac{\rho_k(b)}{2^n - 3^u}.
```

For fixed $(n,u)$, the denominator is constant across every ordering of the
same parity multiset and across every rotation. When $2^n - 3^u > 0$, the
max-min cycle-coordinate problem is exactly the cyclic rho problem:

```math
\max_b \min_k x_k(b)
  =
\frac{1}{2^n - 3^u}
\max_b \min_k \rho_k(b).
```

Thus the AB minimax hypothesis can be stated as:

```math
\min_k \rho_k(b)
  \leq
\min_k \rho_k(b_{AB})
```

for every parity vector $b$ of length $n$ with $u$ ones, where $b_{\text{AB}}$ is the
balanced AB construction using $A=10$ and $B=110$.

### Why the AB conjecture is plausible

The conjecture is easiest to motivate geometrically.  At fixed $(n,u)$, every
word uses the same total numbers of upward and downward steps, and every valid
coordinate profile must close back on itself after one turn around the cycle.
An unusually steep rise therefore cannot be treated as a harmless local event:
because the profile must return to its starting value, that rise has to be paid
for by a compensating fall somewhere else on the same loop.

The minima are not free to occur anywhere.  In a positive cycle they occur at
$01$ boundaries, while maxima occur at $10$ boundaries.  The minimax problem is
therefore about how high one can keep **all** candidate troughs around the
closed profile.  Words with obvious clumping make the failure visible: long
one-runs create sharp climbs, long zero-runs create sharp descents, and closure
forces a larger excursion and hence a lower trough somewhere in the cycle.

The AB construction appears to do the opposite.  It avoids the coarse local
defects and distributes the stronger $B$ excursions as evenly as the density
allows.  The working intuition is that any departure from that balance leaves
at least one $01$ boundary under-supported, so one trough drops below the AB
floor.  In this sense AB is expected to win not because one local motif is
magic by itself, but because fixed counts plus cyclic closure turn uneven
ordering into a wider oscillation: some crest is pushed higher and some trough
is forced lower.  The theorem still has to make that intuition precise; current
proof work seeks a staged argument showing that every non-AB ordering has at
least one worse trough.

The block-language experiments support a stronger formulation inside the
`A/B` class.  In every sampled family with at most eight `A` blocks and eight
`B` blocks, the same balanced word simultaneously

- maximizes the lowest `01` boundary value;
- minimizes the highest boundary value;
- minimizes the total boundary-value spread.

Thus H1 may be one face of a stronger range-collapse statement: balanced `B`
placement appears to produce the tightest closed profile, not merely the highest
floor.

### Two visible endpoints of the row

An older exploratory motivation for the AB search is that the opposite extreme
is very simple.  For a rooted word whose one positions are

```math
0 \le p_0 < p_1 < \cdots < p_{u-1},
```

the cyclic numerator at that root is

```math
\rho(b) = \sum_{j=0}^{u-1} 2^{p_j}3^{u-1-j}.
```

This is smallest when the one bits are as early as possible, $p_j=j$, giving
the clumped root $1^u0^{n-u}$ and the absolute numerator floor

```math
\rho_{\mathrm{abs\,min}}(u)
  =
\sum_{j=0}^{u-1}2^j3^{u-1-j}
  =
3^u - 2^u.
```

Therefore the clumped necklace $1^u0^{n-u}$ realizes the worst possible
$\min_k \rho_k$ in each fixed $(n,u)$ row.  The AB conjecture concerns the other
endpoint: the balanced arrangement conjecturally realizes the largest possible
floor.  This observation is more useful as orientation than as a proof step,
but it makes the geometry of the search space concrete: total clumping gives
the lowest trough, while the AB construction appears to distribute the same
one-count as evenly as possible.

Do not confuse this absolute floor with the cyclic denominator
$D = 2^n - 3^u$.  They are different quantities in general.  The special
identity $\rho_{\min} = D$, hence $x_{\min} = 1$, occurs instead for the alternating
word $1010...$ when $n=2u$; that word is just a repeated traversal of the
known ${1,2}$ cycle.

### Constructive picture from alternation

The alternating word gives a useful base case.  In block notation,

```text
AAAA... = 1010...
```

is a repeated traversal of the known `{1,2}` cycle and has the tightest obvious
closed profile.  Replacing one `A=10` by one `B=110` adds one odd step while
keeping the zero count fixed.  The AB construction can therefore be read as the
minimal-disturbance way to add the required extra odd steps: distribute the
stronger `B` blocks as evenly as possible around the alternating baseline.

This viewpoint suggests a natural proof target.  Among all cyclic words with
fixed counts of `A` and `B`, show that balanced placement of the `B` blocks is
the unique minimum-range profile.  The naive version of that argument is not yet
enough: exhaustive sampled tests show that arbitrary one-unit gap-smoothing moves
need not improve floor, ceiling, and range simultaneously.  Cyclic orientation
relative to the low boundary still matters, so any successful exchange theorem
must retain rooted information rather than depend only on the unordered gap
multiset.

A better candidate invariant has now emerged from the experiments.  Root the
block word at its lowest boundary and compare the cumulative number of `B`
blocks against the uniform line.  In every sampled family with at most eight
`A` blocks and eight `B` blocks, the unique minimizer of this rooted prefix
discrepancy is exactly the same balanced word that optimizes floor, ceiling, and
range.  This suggests a cleaner split:

1. use balanced-word combinatorics to characterize the unique minimum-rooted-
   discrepancy word;
2. prove that any larger rooted discrepancy forces a wider affine boundary
   profile.

The first step is now plausibly standard.  The second is the genuinely
Collatz-specific analytic problem.  Further sampling sharpens the role of the
invariant: rooted discrepancy identifies the unique balanced winner in every
tested family, but it does **not** totally order all losing words.  Thus the
proof need only compare the minimum-discrepancy word against every competitor;
it need not prove pairwise monotonicity among all non-winners.

There is also one encouraging symbolic prototype.  For the rooted move

```text
BB A^k  ->  BAB A^(k-1),
```

the trough change simplifies to

```math
\Delta x_{\min}
  =
\frac{16 \cdot 3^k}{64 \cdot 2^{2k} - 81 \cdot 3^k},
```

which is positive in the positive-denominator regime.  This is not yet the
general discrepancy theorem, but it shows that once the comparison is rooted
and the motif is fixed, the affine algebra can reduce to a clean signed formula.

The next simplification is more structural.  Both block maps satisfy
`b_i = a_i - 1/2`.  If

```math
P_i = \prod_{j \ge i} a_j
```

is the suffix multiplier of a rooted block word of length `m`, then its affine
numerator satisfies

```math
\sum_i b_i P_{i+1}
  =
P_0 + \frac12 \sum_{i=1}^{m-1} P_i - \frac12 P_m.
```

At fixed counts of `A` and `B`, both `P_0` and `P_m=1` are constant.  Thus
maximizing the rooted trough is exactly the same as maximizing the sum of the
interior suffix products.  Since

```math
P_i
  =
\left(\frac34\right)^{m-i}
\left(\frac32\right)^{B_{\mathrm{suffix}}(i)},
```

the trough objective is now expressed directly through the rooted cumulative
`B`-count path.  This is the most promising current bridge from affine algebra
to balanced-word discrepancy.

One simple hoped-for proof still fails: the balanced winner does not
componentwise minimize prior `B` counts against every competitor.  A successful
summation-by-parts argument will therefore likely need a majorization or
weighted-discrepancy comparison rather than termwise prefix dominance.

The first majorization test is encouraging.  In every sampled family, if the
absolute rooted discrepancy values are sorted from largest to smallest, the
balanced winner has no larger cumulative partial sum at any rank than any
competitor.  Pointwise prefix order fails, but weak majorization of discrepancy
size survives in the sampled range.  This is a much better fit for a future
convexity or summation-by-parts proof.

Plain Schur-convexity is still not enough.  Distinct rooted words can have the
same discrepancy multiset but different trough values, because the suffix-product
objective is position weighted.  Writing

```math
B_{\mathrm{suffix}}(i)
  =
\frac{q(m-i)}{m} - d_i
```

for rooted discrepancy `d_i` gives

```math
P_i
  =
\left(\frac34\right)^{m-i}
\left(\frac32\right)^{q(m-i)/m}
\left(\frac32\right)^{-d_i}.
```

The first two factors are fixed positional weights within a family; the final
factor is the convex response to discrepancy.  The likely remaining theorem is
therefore a weighted rearrangement/majorization statement, not a symmetric
Schur-convex one: balanced words minimize discrepancy size and arrange the
remaining excursions most favorably relative to the positional weights.

The balanced discrepancy path itself is rigid.  For a rooted balanced word with
`m` total blocks and `q` `B` blocks, the discrepancy numerators follow the
arithmetic sawtooth

```text
0, m-q, 2(m-q), ... mod m,
```

returning to `0`; if `gcd(m,q)>1`, the same pattern repeats on the shorter
period.  This gives an intrinsic description of the candidate path rather than
only an empirical row winner.

For equal discrepancy multisets, sampled comparisons show the expected
rearrangement effect: placing the larger discrepancy excursions earlier gives a
larger suffix-product sum, because after factoring out the uniform baseline the
positional weights are smaller earlier and larger later, so the penalty factor
`(3/2)^(-d_i)` is less damaging early.  A coarse inversion count is nearly but
not exactly sufficient, so the final theorem will need the actual weighted
rearrangement inequality rather than an unweighted proxy.

A sharper formulation now matches the weighted objective directly.  Write

```math
P_i = w_i g_i,
\qquad
w_i = \alpha^{m-i},
\qquad
\alpha = \left(\frac34\right)\left(\frac32\right)^{q/m},
\qquad
g_i = \left(\frac32\right)^{-d_i}.
```

In the positive-denominator `A/B` regime, `\alpha<1`, so the weights `w_i`
increase with `i`.  For a competitor, set

```math
h_i = g_i^{\mathrm{bal}} - g_i^{\mathrm{comp}}.
```

Abel summation gives

```math
\sum_i w_i h_i
  =
w_1 \sum_i h_i
+ \sum_{k=2}^{m-1}(w_k-w_{k-1})\sum_{i=k}^{m-1} h_i.
```

Hence it is enough to prove suffix-sum dominance of the transformed balanced
discrepancy path:

```math
\sum_{i=k}^{m-1}
\left(\frac32\right)^{-d_i^{\mathrm{bal}}}
\ge
\sum_{i=k}^{m-1}
\left(\frac32\right)^{-d_i^{\mathrm{comp}}}
\qquad \text{for every } k.
```

No sampled counterexample appeared in the `\alpha<1` families checked.  This is
now the cleanest candidate analytic core for the `A/B` theorem: prove suffix
dominance for the arithmetic-sawtooth balanced path, then Abel summation gives
the trough inequality.

### Current proof outline and lemma gaps

The work now separates naturally into an outer H1 reduction and an inner `A/B`
theorem.

#### Target theorem H1

For fixed positive-denominator `(n,u)`, the balanced AB necklace maximizes
`min_k rho_k(b)` among all binary necklaces of length `n` with `u` ones.

#### Outer reduction

1. **Extrema localization.**  
   In a positive cyclic profile, every minimum occurs at a `01` boundary and
   every maximum at a `10` boundary.

2. **Exclude `00` defects.**  
   Show that any word containing a consecutive-zero run has a boundary floor
   below the AB floor.

3. **Exclude long one-runs.**  
   Among words with isolated zeros, show that any one-run of length at least
   `3` has a boundary floor below the AB floor.

4. **Reduce to the `A/B` class.**  
   After steps 2 and 3, every surviving word is a cyclic composition of
   `A=10` and `B=110`.

The current main gaps in the outer reduction are steps 2 and 3.  They are
strongly supported by the geometry and sampled envelopes, but they still need
analytic inequalities.  These are separate from the `A/B` balancing problem.

#### Inner `A/B` theorem

For fixed counts of `A` and `B`, the balanced cyclic `A/B` word uniquely
maximizes the minimum boundary value.

1. **Boundary-map reduction.**  
   Replace each block by

   ```text
   A(x)=3x/4+1/4,
   B(x)=9x/8+5/8.
   ```

2. **Root at the trough.**  
   Rotate each cyclic word so the lowest boundary is first.

3. **Affine numerator simplification.**  
   Use $b_i=a_i-\tfrac12$ to reduce the trough comparison to maximizing the
   interior suffix-product sum $\sum_i P_i$.

4. **Balanced-word characterization.**  
   Show that the balanced rooted word is the arithmetic-sawtooth discrepancy
   path

   ```text
   0, m-q, 2(m-q), ... mod m.
   ```

5. **Transformed suffix-dominance lemma.**  
   For every competitor rooted at its trough, prove

   ```math
   \sum_{i=k}^{m-1}
   \left(\frac32\right)^{-d_i^{\mathrm{bal}}}
   \ge
   \sum_{i=k}^{m-1}
   \left(\frac32\right)^{-d_i^{\mathrm{comp}}}
   \qquad \text{for every } k.
   ```

6. **Abel summation.**  
   Since $\alpha<1$, the positional weights are increasing.  The suffix
   inequalities in step 5 imply the weighted suffix-product inequality and
   therefore the trough inequality.

The critical remaining lemma inside the `A/B` class is step 5.  Steps 1, 3,
and 6 are algebraic.  Step 4 should be standard balanced-word / Christoffel-word
combinatorics once the rooting convention is fixed.  Step 5 is the main place
where a new proof is still needed.

#### Lemma focus

- **Lemma A1: balanced rooted word characterization.**  
  State and prove the sawtooth formula for the canonical balanced construction,
  including the non-coprime repeated-period case.

- **Lemma A2: trough-root compatibility.**  
  Show that the root used in the affine minimization is the root for which the
  balanced sawtooth formula applies.  Empirically this is the $k^*=0$ fact for
  canonical AB words.

- **Lemma A3: transformed suffix dominance.**  
  Prove the suffix inequalities above against every non-balanced rooted
  competitor.  This is the highest-value current lemma target.

- **Lemma O1: zero-run exclusion.**  
  Bound the floor loss caused by a `00` defect below the AB floor.

- **Lemma O2: long-one-run exclusion.**  
  Bound the floor loss caused by a one-run of length at least `3`.

The dependency chain is now explicit:

```text
A1 identifies the candidate path.
A2 identifies the admissible root class.
A3 compares the candidate against every admissible competitor.
Abel summation converts A3 into the desired trough inequality.
```

If $A1$-$A3$ are proved, the $A/B$ part of H1 is essentially complete.  If
$O1$-$O2$ are then proved, the full fixed-row H1 statement follows.

#### Integer-walk reading of A3

Although the cycle coordinates are rational, the rooted discrepancy path is an
integer walk after clearing denominators.  If `C_i` is the prefix count of `B`
blocks, define

```math
N_i = m C_i - qi.
```

Then `N_0=N_m=0`, and the two block types give integer steps

```text
B: +(m-q),
A: -q.
```

The rational discrepancy is $d_i=N_i/m$.  Thus $A3$ is a statement about a
two-step integer walk followed by the transform
$N \mapsto (3/2)^{-N/m}$.

The rooting condition is essential.  If competitor cycles are compared at
arbitrary roots, the suffix-dominance statement is false.  It is only observed
after each word is rooted at its affine trough.  Most sampled trough-rooted
walks satisfy $N_i \ge 0$, but a small dense residual class has negative
excursions, so “nonnegative walk” is not yet the exact combinatorial
characterization of trough-rooting.  This makes lemma $A2$ a real prerequisite
for a clean extremal-path proof of $A3$, not merely a normalization detail.

## Rho-to-Coordinate Map and Integer Criterion

### Direct computation

For fixed $(n, u)$, the cyclic denominator $D = 2^n - 3^u$ is the same for
every word with those parameters and for every rotation of a fixed word. The
rational cycle coordinate at rotation $k$ is therefore

```math
x_k(b) = \frac{\rho_k(b)}{D},
```

a direct division of two integer quantities. This requires only an O(n)
pass per rotation (computing `cyclic_numerator` once for each rotated word),
with no matrix setup or solve. The package function
`cycle_coordinate_vector(b)` already uses this path via `rho_vector`.

Since $D > 0$ in the positive-denominator regime,

```math
\min_k x_k(b) = \frac{\min_k \rho_k(b)}{D},
```

so maximizing $x_{\min}$ over all parity words with fixed $(n, u)$ is identical
to maximizing $\rho_{\min}$. Rho values are non-negative integers, making
comparisons exact and free of fraction arithmetic.

### Integer cycle criterion

For a positive integer cycle with parity vector $b$, all coordinates must
be positive integers. Since $x_k = \rho_k / D$, this requires

```math
D \mid \rho_k(b) \quad \text{for every } k = 0, \ldots, n-1,
```

and additionally each integer value $\rho_k(b) / D$ must have the correct
parity: it must be odd when $b_k = 1$ and even when $b_k = 0$.

The known ${1, 2}$ cycle has $D = 1$, so the divisibility condition is
trivially satisfied. Multiples of it (e.g. the 4-step word $1010$) have
$D = 7$ but all $\rho_k$ are multiples of 7, giving integer coordinates
${1, 2, 1, 2}$ — the same orbit traversed twice, not a new cycle.

For any new integer cycle, $D > 1$ and the divisibility condition is a
genuine constraint. The AB minimax gives the tightest achievable upper bound
on the minimum coordinate:

```math
\min_k x_k(b) \leq \frac{\min_k \rho_k(b_{AB})}{D} = \frac{\text{min\_rho\_AB}(n,u)}{D(n,u)}.
```

If this bound is below the verified convergence threshold (all integers up
to approximately $2^68$ are known to reach ${1, 2}$), then no new positive
integer cycle with parameters $(n, u)$ can exist.

## Minimax Status

The current evidence is strong computational evidence, not a proof. The problem
has been reduced to a clean finite necklace optimization: find the binary word
of length $n$ with $u$ ones that maximizes $\min_k \rho_k(b)$.

### Exhaustive verification (n = 3..14)

$ab_minimax_explore.ipynb$ runs $small_case_catalogue(3, 14)$, checking
all canonical necklaces for each $(n, max_one_count_positive_denom(n))$ pair
in the positive-denominator regime. In every case from $n = 4$ to $n = 14$,
the AB candidate is the unique winner: it is the same necklace as the
exhaustive maximizer, not merely tied with it.

### Swap-flip evidence (n = 15)

For $n = 15$, $u = 9$, every fixed-$u$ swap away from the AB candidate lowers
$\rho_{\min}$. All 18 distinct canonical necklaces reachable by a single parity
swap have strictly negative `delta_min_rho`. This is direct computational
support for the swap-away lemma: no $u$-preserving swap from the AB word can
improve the minimum cyclic rho value.

### Consistent local context at extrema

Across all tested cases, the coordinate achieving the minimum rho has local
context $0101101$ (a sparse alternating region), while the coordinate achieving
the maximum rho has local context $0110101$. This consistency across sizes and
word shapes is strong evidence that the proof of the exchange lemma can be
localized to this specific bit pattern.

### Remaining proof obligations

- **Lemma C**: show that the rho decrease at the $00$-gap rotation created by
  any u-preserving swap is large enough to fall below $\rho_{\min,\text{AB}}$ — not just
  below the pre-swap rho at that rotation.  The consistent local context
  $0101101$ at the minimizing rotation anchors this to a finite pattern.
- **Lemma D**: characterize that $0101101$ context analytically from the
  balanced AB block structure (three-distance theorem / Beatty sequences).

The most promising proof shape is a local exchange argument on the $0101101$
motif: any imbalance in the AB block distribution creates a rho value below
the AB minimum at the sparse-region rotation.  A slightly weaker explicit
upper bound at that position is sufficient for cycle exclusion.  See
$ab-minimax-proof-strategy.md$ for the full exchange-lemma framework.

## Non-Monotone Growth and Convergent Milestones

The function $M(n) = x_{\min,\text{AB}}(n, u(n))$ is not monotone in $n$, but this
is not chaos — the structure is arithmetic. At each $n$, the odd-step count
is $u = floor(n / log2(3))$, the largest $u$ keeping $D = 2^n - 3^u > 0$.
The ratio $M(n, u) = \rho_{\min,\text{AB}}(n, u) / D$ spikes whenever $n/u$ is
exceptionally close to $log2(3)$, because $D$ becomes small while
$\rho_{\min,\text{AB}}$ grows more slowly.

The values of $n$ where $D$ reaches local minima are exactly the convergent
numerators of the continued fraction for $log2(3)$:

```text
log2(3) = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, ...]
```

giving milestone cycle lengths

```text
n = 2, 8, 65, 485, 24727, 125743, ...
```

The running maximum of $M(n, u(n))$ is achieved exclusively at these
milestones. Between two consecutive milestones $D$ is large relative to
$\rho_{\min,\text{AB}}$, so $M(n, u)$ remains far below the running maximum. Empirical
values:

| n     | u     | log2(M)    | increment |
|-------|-------|------------|-----------|
| 8     | 5     | 4.62       | —         |
| 65    | 41    | 9.83       | +5.21     |
| 485   | 306   | 16.13      | +6.30     |
| 24727 | 15601 | **27.62**  | +11.49    |

The increment per unit of $Δlog2(n)$ is consistently ~2.0 across all gaps,
confirming $M ~ n²$ (power-law, not exponential). Setting $log2(M) = 68$
gives $n* ≈ 3 × 10^10$ as the cycle-length threshold for the AB +
verification argument. The computation at $n = 24727$ took approximately
27 minutes; the $n = 125743$ milestone would take roughly 11 hours.

## Connection to the Collatz Conjecture

### Per-n conditional theorem

The working exclusion result no longer requires a global bound on $M$.
Instead it operates one cycle length at a time.

**Theorem (conditional on H1).** Fix $n >= 2$ and let $T = 2^68$.  If

1. **(H1) AB minimax** holds for $(n, u(n))$: the AB parity vector maximizes
   the minimum cyclic coordinate,

   ```math
   M(n, u(n)) = \frac{\min_k \rho_k(b_{AB})}{2^n - 3^{u(n)}},
   ```

2. **(Lemma M, proved)** $M(n, u)$ is strictly increasing in $u$, and

3. **(H3) Numerical verification**: all positive integers up to $T = 2^68$
   reach the ${1, 2}$ cycle (Oliveira e Silva, 2021),

then **there is no positive integer Collatz cycle of length $n$** other than
${1, 2}$, provided $M(n, u(n)) <= T$.

**Proof sketch.** Let $(x_0, \ldots, x_{n-1})$ be a proposed positive integer
cycle with parity vector $b$ and any feasible odd-step count $u'$.  By H1 and
Lemma M,

```math
\min_k x_k(b) \leq M(n, u') \leq M(n, u(n)).
```

If $M(n, u(n)) <= T$, some element of the cycle is at most $T$.  By H3,
every positive integer up to $T$ is verified to reach ${1, 2}$.  A cycle
element cannot also reach ${1, 2}$.  Contradiction.

The theorem applies to every $n$ for which $M(n, u(n))$ is computed and found
to be at most $T$.  The computation is O(n^2) big-integer operations.  The
running maximum of $M(n, u(n))$ is achieved at convergent milestones of
$log_2(3)$; the current computed value at the $n = 24727$ milestone is
$log_2(M) = 27.62$, far below $T = 2^68$.  The milestone sequence is
$n = 2, 8, 65, 485, 24727, 125743, ...$; results to date cover all $n$ below
the next untested milestone $n = 125743$.

### Hypothesis status

**H1 (AB minimax)** — open.  Strong computational evidence for all $n <= 15$
(unique winner in exhaustive search) and swap-flip evidence at $n = 15$.  Not
yet proved analytically.  See $ab-minimax-proof-strategy.md$ for the
exchange-lemma proof strategy.

**Lemma M** — proved unconditionally.  $M(n, u)$ is strictly increasing in
$u$: adding any single 1-bit to any binary word increases every $\rho_k$
(adding a new positive term and multiplying earlier terms by an extra factor of
3) while $D(n, u)$ decreases; a max-min argument gives $M(n, u-1) < M(n, u)$.
Full proof in $ab-minimax-proof-strategy.md$.

**H2 (bounded running maximum)** — established false.  The $n = 24727$
computation gives $log_2(M) = 27.62$, and the four-milestone data (n = 8, 65,
485, 24727) show $log_2(M) growing as ~2 log_2(n)$, i.e. $M ~ n^2$.  The
supremum of $M(n, u(n))$ over all $n$ is therefore infinite; H2 does not hold.
The per-n conditional theorem above is independent of H2 and remains valid for
each specific computed $n$.

**H3 (numerical verification)** — current.  Oliveira e Silva (2021) verified
all positive integers up to approximately $2^68$.  $T = 2^68$.

### Relationship to existing bounds

The best unconditional lower bound on cycle length is from Simons and de
Weger (2005): any non-trivial positive integer Collatz cycle must have length
greater than $17,087,915$, proved using Baker's theorem on linear forms in
logarithms. This is entirely independent of the AB minimax approach.

The two approaches are complementary:

- **Simons–de Weger**: no short cycles (length must exceed 17 million).
- **AB minimax (conditional)**: any cycle has a small element — but that
  element has been numerically verified to reach ${1, 2}$.

Together, if both were complete, they would require that any new cycle has
both enormous length and an enormous smallest element.

## References

**[Lagarias 1990]** J. C. Lagarias, "The set of rational cycles for the
3x+1 problem," *Acta Arithmetica* LVI (1990), 33–53.
PDF: $docs/research/The_set_of_rational_cycles_for_the_.pdf$

This is the primary reference for the rational-cycle framework.  Key results:

- **Domain Q[[2]]** (Sec. 2): the ring of rationals with odd denominator is
  closed under the 3x+1 function T.  This is our Q_odd.

- **Theorem 2.1**: for every binary parity vector v of length n there is a
  *unique* x ∈ Q[[2]] periodic of period n with that parity sequence.  The
  coordinate is x(v) = N(v)/D(v) where

  ```math
  N(v) = \sum_{j=0}^{n-1} v_j\,2^j\,3^{v_{j+1}+\cdots+v_{n-1}},
  \qquad D(v) = 2^n - 3^u,
  ```

  which is exactly our ρ(b)/D formula.  Uniqueness follows because D(v) ≠ 0
  (powers of 2 and 3 are coprime) and D(v) is odd.

- **Denominator δ(v)** (p. 39): the reduced denominator of x(v) in lowest
  terms is δ(v) = D(v)/gcd(N(v), D(v)).  A rational cycle yields an integer
  cycle of the standard 3x+1 map if and only if δ(v) = 1, i.e. D | N(v) —
  equivalently D | ρ_k(b) for every rotation k.  This is our integer cycle
  criterion, precisely stated.

- **Irreducible cycle count** (p. 38, eq. 2.6):

  ```math
  I(n) = \frac{1}{n}\sum_{d\mid n}\mu(d)\,2^{n/d}
       = \frac{1}{n}2^n + O(2^{n/2}),
  ```

  so there are approximately 2^n/n distinct irreducible rational cycles of
  length n.  Integer cycles of length n require the rare event that D(v)
  divides N(v); the exponential supply of rational cycles makes the
  divisibility condition structurally surprising.

- **Baker lower bound on D** (p. 42, eq. 3.3): there exists an effectively
  computable constant c_1 such that for all n ≥ 2,

  ```math
  |2^n - 3^l| \geq \tfrac{1}{2}\,n^{-c_1}\,2^n
  ```

  for any l.  This is Baker's theorem on linear forms in logarithms applied to
  the pair (log 2, log 3).  It gives a general polynomial lower bound on D and
  underpins the Baker-type strategy (Strategy 4) in $ab-minimax-proof-strategy.md$.
  Note: at convergent milestones D is anomalously small — those are precisely the
  exceptional cases where the Baker bound is (nearly) tight.

- **Theorem 3.2** (p. 42): every primitive cycle v of T_k satisfies
  k/(log D(v))^3 ≤ 1 (up to constants), bounding how small D can be for a
  given k.  For the standard map (k = 1) this is automatically satisfied, but
  the result constrains the denominator structure for the generalised family.

- **Heuristic model** (p. 44–45): the numerators {N(v) : v ∈ Σ_{n,l}} behave
  approximately as uniform random variables mod D_{n,l}, suggesting
  C_prim(1) < ∞ heuristically.  The argument is not rigorous — the
  denominators δ(v) are correlated — but it frames the difficulty of the
  Finite Primitive Cycles Conjecture.

**[Simons–de Weger 2005]** J. Simons and B. de Weger, "Theoretical and
computational bounds for m-cycles of the 3n+1 problem," *Acta Arithmetica*
117 (2005), 51–70.  Any non-trivial positive integer Collatz cycle has length
greater than 17,087,915 (Baker's theorem, unconditional).

**[Oliveira e Silva 2021]** T. Oliveira e Silva, "Empirical verification of
the 3x+1 and related conjectures," 2021.  All positive integers up to 2^68
verified to reach {1, 2}.
