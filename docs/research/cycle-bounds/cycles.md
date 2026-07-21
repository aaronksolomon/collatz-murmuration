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
is exactly the constraint that $D$ divides $\rho_k(b)$ for every rotation $k$,
with $\rho_k(b)/D$ being odd when $b_k = 1$ and even when $b_k = 0$.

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

The companion note `cyclic-matrix-lattice-program.md` treats the same sparse
operator family as an integer-lattice object and records the Smith normal form
experiment suggesting a cyclic cokernel of order $|2^n - 3^u|$.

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
$\min_k \rho_k$ in each fixed $(n,u)$ row.  The AB theorem identifies the other
endpoint: on the AB-admissible rows, the balanced arrangement realizes the
largest possible floor.  This observation is more useful as orientation than as
a proof step, but it makes the geometry of the search space concrete: total
clumping gives the lowest trough, while the AB construction distributes the same
one-count as evenly as possible.

Do not confuse this absolute floor with the cyclic denominator
$D = 2^n - 3^u$.  They are different quantities in general.  The special
identity $\rho_{\min} = D$, hence $x_{\min} = 1$, occurs instead for the alternating
word $1010...$ when $n=2u$; that word is just a repeated traversal of the
known $\{1,2\}$ cycle.

The opposite endpoint is also useful orientation. The clumped necklace gives
the absolute worst row minimum, while the AB construction gives the best row
minimum on the AB-admissible rows. The formal theorem lives in
`../ab-minimax/ab-minimax-proof.md`; the exploratory route remains in
`../ab-minimax/ab-minimax-development-notes.md`.

This endpoint language overlaps the circuit / high-cycle terminology in the
cycle literature.  Steiner's circuit result excludes positive-integer circuits
apart from the trivial cycle, and Knight's high-cycle result excludes
positive-integer high cycles; the high-cycle parity word is the balanced
Christoffel word.  Knight's open preprint is available at
<https://hal.science/hal-04261183/file/main.pdf>.  The shifted-rho cascade note
`../rho-cascade/rho-dyadic-affine-cascade.md` should be read as numerator-side structure and a
local-root explanation, not as a replacement for the established cyclic
extremal results.

The promising new bridge is local rather than endpoint-level.  For an adjacent
bit swap, all but one cyclic root obey the rooted adjacent-swap formula; the
single root where the swapped pair crosses the rotation boundary receives a
large opposite correction.  Therefore the change in the cyclic minimum is

```math
\rho_{\min}(b')-\rho_{\min}(b)
=
\min_s\bigl((\rho_s(b)-\rho_{\min}(b))+\Delta_s\bigr),
```

where $\Delta_s=\rho_s(b')-\rho_s(b)$.  This root-switch formula is recorded in
`../rho-cascade/rho-dyadic-affine-cascade.md`.  It is a useful way to analyze why local rooted
monotonicity leads toward balanced words but does not directly prove cyclic
monotonicity.

The current proof-search conjecture is local-to-global: every non-Christoffel
necklace in a fixed row should have an adjacent swap that strictly increases
$\rho_{\min}$, while the Christoffel / high-cycle necklace has no improving
adjacent swap.  In gap language, adjacent swaps transfer one zero between
neighboring one-gaps; the endpoint requires recursive gap balance, not only
first-level equality of the gap sizes.

The global endpoint itself has a simpler centered-walk proof.  If $z=n-u$ and
$\gamma_i$ are the zero gaps between consecutive one bits, then some cyclic root has
all prefix zero-counts bounded by $\lfloor tz/u\rfloor$.  This gives

```math
\rho_{\min}(b)
\le
\sum_{t=0}^{u-1}2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
```

with equality for the lower mechanical / Christoffel gap word.  Thus the local
root-switch program is a stronger ascent statement, not the shortest proof of
the fixed-row high endpoint.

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

The known $\{1, 2\}$ cycle has $D = 1$, so the divisibility condition is
trivially satisfied. Multiples of it (e.g. the 4-step word $1010$) have
$D = 7$ but all $\rho_k$ are multiples of 7, giving integer coordinates
$\{1, 2, 1, 2\}$ — the same orbit traversed twice, not a new cycle.

For any new integer cycle, $D > 1$ and the divisibility condition is a
genuine constraint. The AB minimax gives the tightest achievable upper bound
on the minimum coordinate:

```math
\min_k x_k(b) \leq \frac{\min_k \rho_k(b_{AB})}{D} = \frac{\text{min\_rho\_AB}(n,u)}{D(n,u)}.
```

If this bound is below the verified convergence threshold (all integers up
to approximately $2^71$ are known to reach ${1, 2}$), then no new positive
integer cycle with parameters $(n, u)$ can exist.

## Research Map

The current cycle program now has three companion documents:

- `../ab-minimax/ab-minimax-proof.md` proves the AB-row minimax theorem; the companion
  `../ab-minimax/ab-minimax-development-notes.md` keeps the exploratory route and supporting
  lemmas.
- `cycle-length-bound-standalone.md` proves the finite AB upper bound used for the
  cycle-length application.
- `cycle-length-bounds-reference.md` preserves the longer exploratory and
  computational note around Lemma M, denominator near-misses, milestones, and
  older asymptotic routes.

The older computational evidence for H1 is now only a regression check on the
proved AB-row theorem: exhaustive checks cover the tested positive-denominator
rows through $n=14$, while $n=15$ currently contributes swap evidence rather
than an exhaustive row proof.  The finite cycle-length argument is now closed by
bounding the already-identified AB value

```math
M(n,u(n))
  =
\frac{\rho_{\min,\text{AB}}(n,u(n))}{D(n,u(n))}
```

through the range needed to compare with the verified $2^{71}$ threshold.  The
proof in `cycle-length-bound-standalone.md` uses a direct AB envelope and an exact
continued-fraction certificate for the top-row ratio $n/u(n)$.

## Conditional Implication for Integer Cycles

Fix a range of lengths $n<n^*$ and let $T=2^{71}$. If the following hold
throughout that range:

1. **AB-row minimax theorem.** The balanced AB word maximizes
   $\min_k \rho_k(b)$ at the relevant fixed row.
2. **Lemma M.** $M(n,u)$ is strictly increasing in $u$.
3. **AB bound.** The AB minimum satisfies
   $x_{\min,\text{AB}}(n,u(n))\le T$.
4. **H3.** Every positive integer up to $T$ is known to reach the $\{1,2\}$
   cycle.

then no positive integer Collatz cycle other than $\{1,2\}$ can have a length
in that range.

**Proof sketch.** Let a proposed cycle have length $n$, parity word $b$, and
feasible odd-step count $u'$. The AB-row theorem and Lemma M give

```math
\min_k x_k(b)
  \le
M(n,u')
  \le
M(n,u(n))
  =
x_{\min,\text{AB}}(n,u(n)).
```

By the AB bound, some coordinate is at most $T$. By H3, that coordinate reaches
$\{1,2\}$, contradicting membership in a different cycle.

The older smooth near-quadratic fit suggested a threshold near
$3\times10^{10}$, but the proved direct envelope is stronger: it keeps the AB
maximum below $2^{71}$ through

```math
n\le 114{,}208{,}327{,}603.
```

The next upper semiconvergent of $\log_2 3$ is
$114{,}208{,}327{,}604/72{,}057{,}431{,}991$, where the same direct envelope
already exceeds the $2^{71}$ threshold.

### Component status

| Component | Status | Detail |
|---|---|---|
| H1 / AB minimax | Proved | Full proof in `../ab-minimax/ab-minimax-proof.md`; older computations now serve as regression checks |
| Lemma M | Proved | Restated in `cycle-length-bound-standalone.md`; development in `cycle-length-bounds-reference.md` |
| AB bound through a target range | Proved | `cycle-length-bound-standalone.md` proves $M(n,u(n))<2^{71}$ through $n=114{,}208{,}327{,}603$ |
| H3 numerical verification | Current | Barina verified all positive integers below $2^{71}$ |

### Relationship to existing bounds

The historical unconditional lower bound on cycle length is from Simons and de
Weger (2005): any non-trivial positive integer Collatz cycle must have length
greater than $17,087,915$, proved using Baker's theorem on linear forms in
logarithms. Hercher's later integer-cycle analysis is stronger for the current
numerical regime.  He proves that every nontrivial cycle has at least $92$ local
minima, and that verification through $3\cdot 2^{69}$ suffices to force
$K>1.375\cdot 10^{11}$ odd members.  Since the current verified range reaches
$2^{71}$, that hypothesis is now met; with $u=K$ and
$n/u>\log_2 3$, any nontrivial integer cycle must therefore satisfy

```math
n>\log_2(3)\cdot 1.375\cdot 10^{11}
  \approx
2.17932343849\cdot 10^{11}.
```

The methods remain complementary, but the comparison is now asymmetric:

- **Simons–de Weger**: no short cycles (length must exceed 17 million).
- **Hercher + current verification**: integer-cycle admissibility already
  forces more than $1.375\cdot 10^{11}$ odd steps, hence total length above
  $2.179\cdot 10^{11}$.
- **AB minimax (conditional)**: the unrestricted rational-word extremal theorem
  proves a clean rowwise floor bound, but its current direct envelope only
  excludes lengths through $114{,}208{,}327{,}603$.

Thus the AB theorem is currently more valuable as structural input than as the
best available integer-cycle bound.  To regain numerical force, the next step is
to combine AB rowwise extremality with the integer-admissibility constraints
summarized in `../hercher/hercher.md`, rather than optimizing over all rational parity
words.  The first focused probes of that hybrid direction are now also recorded
there; they clarify the interaction, but they do not yet expose enough leverage
to justify treating it as an active path to substantially stronger bounds.

## References

**[Lagarias 1990]** Jeffrey C. Lagarias, “The set of rational cycles for the
$3x+1$ problem,” *Acta Arithmetica* **56**(1) (1990), 33–53.
DOI: [10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53).
Online full text: [publisher record and download](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/56/1/106574/the-set-of-rational-cycles-for-the-3x-1-problem),
[EuDML](https://eudml.org/doc/206298).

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
  underpins the denominator-control strategy in `cycle-length-bounds-reference.md`.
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

**[Hercher 2023]** C. Hercher, "There are no Collatz m-Cycles with
$m\le 91$," *Journal of Integer Sequences* 26 (2023), Article 23.3.5.
Proves every nontrivial cycle has at least $92$ local minima and shows that
verification through $3\cdot 2^{69}$ suffices to force
$K>1.375\cdot 10^{11}$ odd members.

**[Barina 2025]** D. Barina, "Improved verification limit for the convergence
of the Collatz conjecture," *The Journal of Supercomputing* 81, Article 810
(2025).  All positive integers below $2^{71}$ verified to reach $\{1,2\}$.
