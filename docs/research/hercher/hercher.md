# Hercher Constraints and the Next Cycle-Bound Direction

## Why this matters

The current AB theorem solves the unrestricted fixed-row problem

```math
M(n,u)=\max_{b:\ |b|=n,\ |b|_1=u}\min_k x_k(b),
```

over all rational cyclic parity words.  It identifies the balanced mechanical
AB word, with

```math
A=10,
\qquad
B=110,
```

as the row maximizer and gives the direct envelope

```math
M(n,u)
  \le
\frac{1}{3\left(2^{n/u-\log_2 3}-1\right)}.
```

That is the right object for the rational minimax theorem, but it is too broad
for the current integer-cycle application.  Hercher studies necessary
conditions for **integer** cycles.  Those conditions constrain local-minimum
blocks, reciprocal sums along odd runs, and the admissible global ratio
$(K+L)/K$; they are not merely another ordering rule inside a fixed unrestricted
row.

With Barina's present verification through $2^{71}$, Hercher's 2023 threshold
already applies: every nontrivial positive integer cycle would have

```math
K>1.375\cdot 10^{11}
```

odd members.  Since positive cycles satisfy

```math
\frac{n}{u}>\log_2 3
\qquad
(u=K),
```

this implies

```math
n>\log_2(3)\cdot 1.375\cdot 10^{11}
  \approx
2.17932343849\cdot 10^{11}.
```

So the current AB-only exclusion through
$114{,}208{,}327{,}603$ is structurally useful but no longer competitive as an
integer-cycle lower bound.

## What Hercher Adds

Write a hypothetical cycle by local-minimum blocks:

```math
1^{k_1}0^{\ell_1}
1^{k_2}0^{\ell_2}
\cdots
1^{k_m}0^{\ell_m},
```

where $m$ is the number of local minima,

```math
K=\sum_i k_i,
\qquad
L=\sum_i \ell_i,
\qquad
n=K+L,
\qquad
u=K.
```

Hercher proves:

1. every nontrivial positive integer cycle has at least $92$ local minima;
2. reciprocal sums along odd rising blocks,

   ```math
   T(n_i)=\sum_{t=0}^{k_i-1}\frac{1}{C^t(n_i)},
   ```

   satisfy sharper one-, two-, and three-block bounds than the crude
   $T(n_i)<3/X_0$ estimate;
3. the weighted global estimates on the $T(n_i)$ constrain
   $(K+L)/K$ strongly enough that, once convergence is verified through
   $3\cdot 2^{69}$, one gets $K>1.375\cdot 10^{11}$.

The first item alone does not help the AB program much.  On an AB row every
block has one zero, so the number of local minima is simply

```math
m=v=n-u,
```

which is already enormous on the large rows of interest.  The useful content is
in the admissibility structure beyond bare local-minimum count.

## Why a Small AB Extension Is Not Enough

The first upper continued-fraction convergent beyond the Hercher odd-count
threshold is

```math
\frac{217{,}976{,}794{,}617}{137{,}528{,}045{,}312}.
```

At that row, the unrestricted AB envelope is already roughly

```math
\log_2 M_{\text{AB,env}}
  \approx
75.43,
```

well above the verified $2^{71}$ threshold.  Thus it is not enough to skip the
old $72$-billion denominator obstruction or gain a tiny constant factor.  Any
useful extension must incorporate materially stronger integer-admissibility
information.

## Revised Target

The natural next object is not just the unrestricted $M(n,u)$, but some
integer-admissible analogue such as

```math
M_{\text{adm}}(n,u)
  =
\max_{b\in\mathcal A(n,u)}
\min_k x_k(b),
```

where $\mathcal A(n,u)$ encodes necessary conditions for a positive integer
cycle.  However, Hercher's method may fit even better as a **row-admissibility**
problem than as a literal fixed-row word filter:

1. AB controls the largest possible floor once a row is fixed.
2. Hercher controls which $(K,L)$ ratios and local-block configurations are
   compatible with an integer cycle whose coordinates all exceed $X_0$.
3. The combined problem is to show that the rows dangerous for the AB envelope
   cannot also satisfy the integer-admissibility constraints.

That is a broader paradigm than "AB wins among all words."  It asks for an
interaction theorem between rowwise extremality and arithmetic admissibility.

## Constraints Worth Encoding

### Directly from Hercher

- block data $(k_i,\ell_i)$ and local-minimum count $m$;
- one-, two-, and three-block estimates for $T(n_i)$;
- the weighted global reciprocal-sum estimate;
- the resulting interval restrictions on $(K+L)/K$.

### Integer-cycle constraints already natural in this project

- divisibility:

  ```math
  D(n,u)\mid \rho_k(b)
  ```

  for every rotation $k$;

- odd-run congruence:

  ```math
  n_i\equiv -1 \pmod{2^{k_i}};
  ```

- parity compatibility of all solved coordinates.

### Auxiliary ideas to keep separate

The "merging predecessor after a long even descent" observation may still be
useful experimentally, but it should be treated as a project-local auxiliary
constraint unless and until it is tied to a cited theorem.  It is not the main
content of Hercher's argument.

## First Experiments

1. Reproduce the Hercher block quantities for small integer examples and for
   candidate rational cycles already handled by the package utilities.
2. For the dangerous continued-fraction rows, record the AB block statistics and
   the exact AB envelope, beginning with
   $217{,}976{,}794{,}617/137{,}528{,}045{,}312$.
3. Translate Hercher's global inequalities into an executable row-admissibility
   test on $(K,L)$ plus admissible block summaries.
4. Only after that, run constrained searches over block words on manageable
   rows to see whether a recognizable extremizer replaces AB once the integer
   constraints are enforced.

The key question is no longer merely whether AB survives one extra filter.  It
is whether the continued-fraction rows that maximize the unrestricted AB
envelope can also occur inside the integer-admissible region.

## Quick Probe Results

The first small exact probe is encouraging.  For a parity word $b$, define the
scale-free odd reciprocal load

```math
R_{\min}(b)
  =
\frac{\min_k x_k(b)}{u}
\sum_{b_i=1}\frac{1}{x_i(b)}.
```

The Hercher global estimate controls the same reciprocal sum, but at the fixed
external threshold $X_0$ rather than at $\min_k x_k(b)$.  Thus $R_{\min}$ is
only a diagnostic, not yet a theorem-level admissibility test.

Nevertheless, exhaustive top-row checks through the currently cheap range show:

- the AB winner has the largest $R_{\min}$ in every tested row
  $5\le n\le14$;
- imposing the toy bound $R_{\min}\le 3/4$ displaces AB immediately in each of
  those rows;
- the best surviving words often begin with one `11100` defect followed by an
  otherwise AB-like tail, so reducing reciprocal load appears to require the
  same wider oscillation that lowers the floor;
- on several rows from $n=10$ onward, an unbalanced but still $A/B$-admissible
  word survives the same toy bound with only about $6\%$--$11\%$ floor loss
  relative to the balanced AB winner.

This is exactly the kind of tension worth pursuing: the AB theorem optimizes
floor height, while Hercher-style reciprocal control appears to push the word
away from the balanced AB geometry.  A tractable intermediate problem may be to
solve the floor-versus-reciprocal tradeoff inside the $A/B$ family before
attacking the full admissible-word class.  The exploratory helpers for this
probe live in `collatz.hercher_analysis`.

## Closing Checks Before Tabling

The final small exact probes do not currently point to a stronger bridge.

### Exact integrality inside near-critical families

For all cyclic $A/B$ block words through $18$ blocks, the only positive integral
solutions found are repetitions of the trivial `A=10` cycle:

```math
A,\ A^2,\ A^3,\ \ldots,\ A^{18}.
```

No nontrivial integral example appeared in the next balanced block alphabets
checked:

| block alphabet | canonical words tested | nontrivial integral hits |
|---|---:|---:|
| `((3,2),)` | $8$ | $0$ |
| `((4,3),(5,3))` | $93$ | $0$ |
| `((3,2),(4,3),(5,3))` | $1374$ | $0$ |

This supports the idea that integrality is genuinely hostile to the
near-critical balanced families, but the data are still too small and too
family-specific to yield a useful theorem by themselves.

### Reciprocal-load pressure

The reciprocal-load diagnostic does move the maximizer away from balanced AB,
but the surviving floor remains too high for the present numerical target:

| imposed normalized load cap | typical best-floor ratio to unrestricted winner on top rows $10\le n\le18$ |
|---:|---:|
| $3/4$ | about $0.90$--$1.00$ |
| $2/3$ | about $0.82$--$0.90$ |
| $1/2$ | about $0.60$--$0.67$ |
| $1/3$ | about $0.39$--$0.44$ when feasible |

Inside the $A/B$ family itself, the toy load cap $2/3$ is often already
infeasible on these small rows; where it is feasible, the best floor remains
roughly $0.80$--$0.88$ of the unrestricted winner.  That is a real geometric
effect, but it is still far from the roughly $21.6\times$ loss needed to clear
the next meaningful continued-fraction obstruction under the current
$2^{71}$ threshold.

### Dangerous-row admissibility

Theorem 27 gives only

```math
\delta
<
\frac{K+L}{K}
<
\delta+\frac{1}{4\log(2)\,X_0}.
```

At $X_0=2^{71}$ the right-hand width is approximately

```math
1.5275\cdot 10^{-22}.
```

Both of the next relevant upper approximants remain inside that theorem-level
window:

| row ratio | excess above $\delta$ |
|---|---:|
| $114{,}208{,}327{,}604 / 72{,}057{,}431{,}991$ | about $1.1034\cdot 10^{-22}$ |
| $217{,}976{,}794{,}617 / 137{,}528{,}045{,}312$ | about $9.4271\cdot 10^{-24}$ |

So Theorem 27 alone does **not** remove the next dangerous rows.  Hercher's
stronger Corollary 29 really uses the residue-class computation, not merely the
global reciprocal-sum estimate.

## Current Assessment

This direction remains mathematically useful, but it does not currently look
like a route to a dramatically stronger cycle-length exclusion:

- the rational minimax theorem and Hercher's integer theorem attack different
  objects;
- the congruence classes become powerful only after one keeps the
  positive-integer order structure that $Q_{\text{odd}}$ deliberately relaxes;
- the presently visible hybrid penalties are nowhere near the order of
  magnitude needed for a $10^{12}$-scale extension, much less a new regime such
  as $10^{14}$.

The reasonable stopping position is:

1. keep the AB theorem and these Hercher notes as reference results;
2. regard a bound around the current $10^{11}$--$10^{12}$ scale as the only
   plausible near-term reach of this line;
3. reopen the direction only if a new integer-admissibility principle appears
   that provably destroys near-critical balanced families rather than merely
   perturbing them.

## Open Rational-To-M-Cycle Question

The broadened sequence-structure survey should keep one Hercher-facing question
open without overstating it.

The rational $Q_{\text{odd}}$ class is useful because every parity word has a
rational cycle coordinate.  It exposes fixed-row extremals, block alphabets,
weighted floor profiles, and residue data without first satisfying positive
integer admissibility.  That freedom is also why the Hercher / Simons force is
lost there: m-cycle bounds exploit local-minimum blocks together with
positive-integer order, reciprocal estimates above a verified threshold,
congruences, and residue restrictions.

The open question is not whether a broad rational theorem directly improves an
integer m-cycle bound.  That is unlikely without restoring the missing
admissibility hypotheses.  The narrower useful question is:

> Does the rational class reveal a block-coordinate extremal statement, a
> residue contrast, or a negative control that sharpens a concrete
> Hercher-style integer admissibility computation once carried back to
> positive m-cycles?

Examples that would count:

1. a rational floor or reciprocal inequality stated in the same
   $(k_i,\ell_i)$ block variables used by the m-cycle arguments;
2. a rational counterfamily showing that a tempting statistic cannot constrain
   cycles without an integer congruence hypothesis;
3. a structured block family whose $\rho$ residues are already visibly hostile
   to divisibility before a row-scale m-cycle estimate is attempted;
4. a generalized `mx+d` contrast that separates balanced symbolic block
   geometry from the special `3x+1` integer obstruction.

Until one of those appears, the rational and Hercher threads should be compared
in survey tables rather than forced into a premature hybrid bound.

## References

- C. Hercher, "There are no Collatz m-Cycles with m <= 91," *Journal of Integer
  Sequences* 26 (2023), Article 23.3.5.
- D. Barina, "Improved verification limit for the convergence of the Collatz
  conjecture," 2025.
