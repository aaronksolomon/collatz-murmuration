# Near-Neutral Integer Trajectories

## Purpose

This note records a first probe of a different possible bridge from actual
integer dynamics back to the cycle-minimax problem.  Instead of asking only
which cyclic parity words maximize the floor, ask what real integer trajectory
segments look like when they are already very close to neutral multiplicative
drift.

For a parity window with length $n$ and one-count $u$, the multiplicative part
of the standard Collatz map contributes

```math
\log_2\left(\frac{3^u}{2^n}\right)
  =
u\log_2 3-n.
```

Thus a first notion of "close to a cycle" is a real integer window whose parity
count is near a best rational approximation to $\log_2 3$ and whose observed
endpoint ratio is also close to $1$.

## First Probe

The first concrete sample used:

```math
n=65,
\qquad
u=41,
```

because $65/41$ is one of the early upper near-approximants to $\log_2 3$.

The sample:

- started from $6000$ odd integers chosen uniformly from $[2^{24},2^{28})$;
- followed each standard Collatz trajectory for $220$ steps;
- retained every $65$-step window with exactly $41$ odd steps;
- called a window *endpoint-close* when

  ```math
  \left|\log_2\frac{x_{i+65}}{x_i}\right|\le 0.05.
  ```

This produced:

| selection | windows | unique parity words |
|---|---:|---:|
| $u=41$ | $8147$ | not deduplicated |
| $u=41$ and endpoint-close | $5339$ | $3872$ |

Among the endpoint-close unique parity words:

| statistic | value |
|---|---:|
| average fraction of one-runs of length at least $5$ | $15.49\%$ |
| average fraction of zero-runs of length at least $5$ | $1.66\%$ |
| windows containing some one-run of length at least $5$ | $98.79\%$ |
| windows containing some zero-run of length at least $5$ | $21.31\%$ |
| windows containing both | $21.26\%$ |
| average longest one-run | $7.71$ |
| average longest zero-run | $3.82$ |

The endpoint-close sample is very close to a random baseline conditioned only on
having $41$ ones among $65$ bits.  The first lesson is therefore modest but
useful: near-neutrality itself does **not** visibly force an exotic run
distribution in this small probe.  It mainly selects one-heavy windows.

## Scaling Heuristic

The row $(65,41)$ is small, but the limiting run law is not specific to that
length.  If

```math
p=\frac{1}{\log_2 3}\approx0.63093,
\qquad
q=1-p\approx0.36907,
```

then a long random word conditioned on one-density $p$ has approximately
geometric run-length tails

```math
\Pr(\text{one-run}\ge r)\approx p^{r-1},
\qquad
\Pr(\text{zero-run}\ge r)\approx q^{r-1}.
```

For $r=5$ this predicts

```math
p^4\approx15.85\%,
\qquad
q^4\approx1.86\%,
```

which already matches the short endpoint-close sample well.  Increasing the
window length mainly sharpens concentration around these percentages.

Since a conditioned random cyclic word has about $npq$ local-minimum blocks,
the expected scale is:

| length $n$ | expected blocks | one-runs $\ge5$ | zero-runs $\ge5$ |
|---:|---:|---:|---:|
| $10^6$ | $2.33\cdot10^5$ | $3.69\cdot10^4$ | $4.32\cdot10^3$ |
| $10^8$ | $2.33\cdot10^7$ | $3.69\cdot10^6$ | $4.32\cdot10^5$ |
| $10^{10}$ | $2.33\cdot10^9$ | $3.69\cdot10^8$ | $4.32\cdot10^7$ |

So the plausible large-scale picture is not "long runs disappear."  It is
"their relative frequencies stabilize."  That matters because positive
fractions by themselves still need not create a large floor penalty.

For example, if a fraction $\beta$ of zero-runs have length at least $5$, then
even before studying their placement one only gets the coarse consequence

```math
\frac{L-m}{L}
  \ge
\frac{4\beta}{1+4\beta}.
```

Representative values are:

| fraction $\beta$ of zero-runs with length at least $5$ | forced extra-zero density |
|---:|---:|
| $1.86\%$ | $6.91\%$ |
| $5\%$ | $16.67\%$ |
| $10\%$ | $28.57\%$ |
| $25\%$ | $50\%$ |

The earlier constrained-minimax experiments in `hercher2.md` already suggest
that even $25\%$--$50\%$ extra-zero density is only a constant-factor effect
unless one also controls how those longer descents are distributed and paired.

## Cyclicizing the Sampled Windows

Each endpoint-close unique parity window can also be treated as a cyclic word in
the fixed row $(65,41)$ and compared with the AB minimax winner in that row.
The ratio

```math
\frac{\min x(\text{sampled word})}{\min x(\text{AB winner})}
```

had the following empirical quantiles:

| quantile | ratio |
|---:|---:|
| minimum | $0.116$ |
| $10\%$ | $0.177$ |
| median | $0.284$ |
| $90\%$ | $0.427$ |
| maximum | $0.678$ |

Restricting to windows that contain both a one-run and a zero-run of length at
least $5$ lowers the median only to about $0.244$.  Requiring at least $10\%$
of one-runs and $10\%$ of zero-runs to have length at least $5$ lowers the
median further to about $0.208$, but the best sampled floor in that subclass is
still about $0.328$ of AB.

So these real-trajectory windows are visibly worse than the balanced AB word,
but still not remotely close to the factor needed for a major new
cycle-length bound.

## Why Marginal Long-Run Percentages Are Weak

A statement such as

```math
\text{"a positive fraction of one-runs and zero-runs have length at least }5\text{"}
```

does not by itself force large oscillation.  The reason is the same balanced
block hierarchy already seen in `hercher2.md`: long one-runs and long zero-runs
can be paired in locally near-critical proportions.

For a block $1^k0^\ell$, the large-scale multiplicative increment in base-$2$
logarithms is

```math
\Delta(k,\ell)
  =
k\log_2 3-(k+\ell).
```

Examples:

| block | $\Delta(k,\ell)$ | multiplier |
|---|---:|---:|
| $(5,1)$ | $+1.925$ | $3.797$ |
| $(1,5)$ | $-4.415$ | $0.046875$ |
| $(5,5)$ | $-2.075$ | $0.237$ |
| $(5,3)$ | $-0.075$ | $0.949$ |

The last row is the key warning.  A long one-run and a long zero-run need not
be dynamically expensive if they occur in a near-critical pair.  Replacing AB
blocks by longer balanced blocks can preserve small local drift, so marginal
run-length statistics alone do not defeat the same geometric mechanism that
made AB extremal in the first place.

The same point is visible numerically.  If every zero-run is forced to have a
common length $z$ and the one-runs are distributed between the two adjacent
integers needed to keep the row near-critical, the resulting balanced families
remain much better than a "long runs are bad" heuristic would suggest:

| forced zero-run length $z$ | paired one-run lengths | floor ratio to AB |
|---:|---:|---:|
| $2$ | $3,4$ | $0.758$ |
| $3$ | $5,6$ | $0.588$ |
| $5$ | $8,9$ | $0.418$ |
| $10$ | $17,18$ | $0.202$ |
| $20$ | $34,35$ | $0.102$ |
| $40$ | $68,69$ | $0.051$ |
| $50$ | $85,86$ | $0.040$ |

Even the extreme statement "all zero-runs have length at least $5$" therefore
suggests only a constant-factor penalty of about $2.4\times$ once one allows
the natural higher-order balanced replacement alphabet.  In this model one
does not reach the roughly $21.6\times$ penalty needed for the $10^{12}$
target until zero-runs are forced into the rough scale of $40$--$50$ steps.
That is vastly stronger than a claim about some positive fraction of runs of
length at least $5$.

## What a New Paradigm Would Need

The present $2^{71}$ verification threshold gives two useful comparison scales:

| target length scale | next relevant envelope height | required improvement over unrestricted AB |
|---|---:|---:|
| about $10^{12}$ | $\log_2 M \approx 75.43$ | about $21.6\times$ |
| about $10^{14}$ | $\log_2 M \approx 87.95$ | about $1.27\cdot 10^5\times$ |

Thus a genuinely stronger theorem would need to control not just the frequency
of long runs, but the **range of the cumulative log walk**

```math
S_j
  =
\sum_{i<j}\Delta(k_i,\ell_i).
```

The scale is revealing:

- one uncompensated $(1,5)$-type descent already has size about $4.415$ bits,
  comparable to the $4.433$ bits needed for the $10^{12}$ target;
- reaching the $10^{14}$ scale would require about $16.95$ bits of forced
  additional loss, comparable to several such descents before enough recovery.

But a positive *percentage* of long runs is not enough.  If the strong positive
and negative increments can alternate or pair into near-critical blocks, the
range of $S_j$ stays bounded instead of growing with the number of blocks.
What would matter is a theorem forcing persistent discrepancy, for example:

- many long zero-runs that cannot be locally matched by proportionate one-runs;
- a lower bound on the cumulative log-walk range;
- or an arithmetic reason why the higher-order balanced block families are not
  integer-admissible.

## Current Assessment

This is worth keeping as a reference direction, but the first probe points
away from a simple long-run-frequency theorem:

1. near-neutral integer windows do not yet show a special long-run signature
   beyond what conditioned random words already predict;
2. when cyclicized, the observed windows are worse than AB but not by the order
   of magnitude required for the next major exclusion;
3. long runs become useful only when one can prove a **discrepancy** statement,
   not merely a marginal frequency statement.

If this line is reopened later, the right statistic is probably the cumulative
log-walk range of real near-neutral windows, together with a comparison against
integer-admissible cyclic words, rather than the isolated counts of long
one-runs and zero-runs.

## Cheap Bridge-Range Pilot

Before starting a larger empirical program, there is one structural limitation
to keep explicit.  Finite parity words are not rare among integers: modulo
$2^n$, the parity-vector map permutes the residue classes.  Therefore every
length-$n$ parity word is realized as the first $n$ bits of some integer
trajectory.  A finite-window experiment can reveal the geometry of rare bridges,
but it cannot by itself reveal an integer-only obstruction.

The cheap first experiment is therefore:

1. fix near-neutral rows $(65,41)$, $(485,306)$, $(4096,2584)$, and
   $(16384,10337)$;
2. sample random binary words with exactly the prescribed one-count;
3. measure the centered fixed-row log-walk range

   ```math
   \operatorname{range}(S)
     =
   \max_j S_j-\min_j S_j,
   \qquad
   S_j
     =
   \log_2(3)\left(
     \sum_{i<j} b_i-\frac{ju}{n}
   \right).
   ```

The pilot sample gave:

| row | samples | mean range | median range | mean range / $\sqrt n$ | $90\%$ quantile |
|---|---:|---:|---:|---:|---:|
| $(65,41)$ | $20000$ | $7.09$ | $6.91$ | $0.879$ | $9.30$ |
| $(485,306)$ | $12000$ | $20.37$ | $19.88$ | $0.925$ | $26.48$ |
| $(4096,2584)$ | $4000$ | $60.52$ | $59.12$ | $0.946$ | $78.19$ |
| $(16384,10337)$ | $1200$ | $121.51$ | $119.10$ | $0.949$ | $156.45$ |

For comparison, the AB bridge in those same rows has range only about

| row | AB range |
|---|---:|
| $(65,41)$ | $1.565$ |
| $(485,306)$ | $1.582$ |
| $(4096,2584)$ | $2.025$ |
| $(16384,10337)$ | $1.820$ |

The target comparison is also stark:

| required extra loss | range threshold | observed share below threshold |
|---|---:|---:|
| $21.6\times$ (`$10^{12}$` scale) | $4.433$ bits | $2.55\%$ at $n=65$, none observed by $n=485$ |
| $1.27\cdot10^5\times$ (`$10^{14}$` scale) | $16.951$ bits | $23.9\%$ at $n=485$, none observed by $n=4096$ |

This is the first genuinely encouraging observation in this direction:
**typical** near-neutral bridges already have vastly more oscillation than the
AB extremizer, and the gap grows on roughly $\sqrt n$ scale.

It also identifies the real obstruction precisely.  The theorem problem is not
to show that most near-neutral words have enough range; that is already
overwhelmingly plausible.  It is to exclude the exceptional low-range tail,
whose canonical examples are the balanced mechanical words already central to
the AB theorem.

The next cheap question, if this is reopened, is therefore not another large
trajectory simulation.  It is a low-range-tail study:

- enumerate or estimate the count of fixed-row bridges with
  $\operatorname{range}(S)\le R$ for small fixed $R$;
- compare those words with mechanical / Christoffel structure;
- then ask whether integer-cycle divisibility can rule out that sharply reduced
  class.

That tail is already cheap to count after rooting a bridge at a minimum.  Let

```math
d_j
  =
n\sum_{i<j} b_i-u j.
```

Then

```math
S_j=\log_2(3)\,\frac{d_j}{n}.
```

So the rooted condition $0\le S_j\le R$ is just a narrow integer strip for
$d_j$, and a simple dynamic program gives exact counts.  The helper
`collatz.bridge_analysis.rooted_centered_strip_count` records this calculation.

For the two thresholds above, the rooted counts imply the following upper
bounds on the share of arbitrary bridges with range at most $R$:

| row | $R=4.433$ bits | $R=16.951$ bits |
|---|---:|---:|
| $(65,41)$ | $2.62\cdot10^{-2}$ | about $1$ |
| $(485,306)$ | $5.54\cdot10^{-22}$ | $2.36\cdot10^{-1}$ |
| $(4096,2584)$ | $7.54\cdot10^{-201}$ | $1.37\cdot10^{-14}$ |
| $(16384,10337)$ | $3.08\cdot10^{-814}$ | $1.86\cdot10^{-63}$ |

These are upper bounds because an unrooted cyclic word can have several
minimizing rotations.  The first two rows agree with the Monte Carlo pilot at
the scale visible there, so the counting model is capturing the right tail.

This shifts the interesting open question again.  Low-range bridges are not
merely unusual; for fixed $R$ they are an exceptionally thin combinatorial
class.  The plausible next theorem shape is:

```math
\text{very low centered range}
\Longrightarrow
\text{highly structured fixed-row word},
```

followed by the arithmetic question of whether those structured words can meet
the cyclic integer divisibility conditions.

## What a $10^{14}$ Result Would Require

The bridge-range pilot is not yet a proof strategy.  A genuinely new exclusion
through $10^{14}$ under the current $2^{71}$ verification threshold would need a
chain like the following.

### Already available

1. **Integer-cycle reduction.**  A positive integer cycle with parity word $b$
   has coordinates

   ```math
   x_k(b)=\frac{\rho_k(b)}{D(n,u)},
   \qquad
   D(n,u)=2^n-3^u,
   ```

   and must satisfy the integer divisibility condition
   $D(n,u)\mid \rho_k(b)$ for every rotation.

2. **Top-row reduction.**  Lemma M reduces a fixed length $n$ to the top
   positive row

   ```math
   u(n)=\left\lfloor \frac{n}{\log_2 3}\right\rfloor.
   ```

3. **Finite continued-fraction reduction.**  The existing direct AB envelope
   reduces the finite problem to upper convergents and semiconvergents of
   $\log_2 3$.  Up to $10^{14}$, the relevant new record row is

   ```math
   \frac{18{,}340{,}740{,}190{,}704}{11{,}571{,}718{,}688{,}839},
   ```

   where the unrestricted AB envelope is about $2^{87.95}$.  With verification
   only through $2^{71}$, a new argument must recover roughly

   ```math
   87.95-71\approx16.95
   ```

   bits of additional loss, i.e. a factor about
   $1.27\cdot10^5$.

### New geometric layer required

4. **Exact rooted bridge formula.**  For a rooted parity word, write

   ```math
   P_j=\frac{3^{\sum_{i<j} b_i}}{2^j}.
   ```

   Then the affine cycle equation gives an exact reciprocal-prefix formula of
   the shape

   ```math
   x_0
     =
   \frac{A}{2(1-A)}
   \sum_{j:\,b_j=1}\frac{1}{P_{j+1}},
   \qquad
   A=\frac{3^u}{2^n}.
   ```

   This is the correct object for a proof.  The centered range is only a
   diagnostic shadow of this weighted reciprocal sum.

5. **Weighted flatness theorem.**  One must prove that if a word stays above the
   $2^{71}$ target on a dangerous row, then its rooted reciprocal-prefix sum is
   so close to the AB maximum that the word lies in a sharply restricted
   "flat-bridge" class.

   Range alone is probably too blunt for this theorem.  A bridge can make one
   short excursion and still have a large range while leaving most reciprocal
   terms nearly unchanged.  The theorem likely needs a weighted occupation or
   deficiency functional tied directly to

   ```math
   \sum_{j:\,b_j=1} P_{j+1}^{-1}.
   ```

6. **Flat-bridge structural theorem.**  The surviving class from the previous
   step must then be classified in a form rigid enough for arithmetic work.
   Possible outputs would be:

   - a bounded-discrepancy language around mechanical words;
   - a finite collection of defect patterns around Christoffel / AB structure;
   - or a finite-state description with parameters depending only on the allowed
     loss, not on $n$.

   The exact rooted-strip counts show why "rare" is not enough.  Even when the
   rooted share at $(4096,2584)$ is only about $10^{-17.47}$ for the
   $16.95$-bit strip, the absolute number of rooted strip bridges is still about
   $10^{1152}$.  Counting rarity does not prove exclusion.

### New arithmetic layer required

7. **Integer-admissibility exclusion for flat bridges.**  After the geometry
   reduces the problem to a flat class, one still needs a theorem excluding
   positive integer cycles inside that class.  Plausible forms are:

   - divisibility $D\mid\rho_k$ is impossible for every nontrivial word in the
     class;
   - Hercher-style residue constraints force a descent or a contradiction for
     every flat-bridge pattern;
   - or the flat class reduces to a small affine subsystem whose nontrivial
     integer cycles can be ruled out directly.

   This is the genuinely hard missing step.  Without it, one only proves that
   dangerous words are combinatorially exceptional, not that they are
   impossible.

8. **Finite certificate through $10^{14}$.**  Finally, combine:

   - the top-row reduction,
   - the continued-fraction record-row certificate,
   - the weighted flatness theorem,
   - and the arithmetic exclusion of the survivor class

   to conclude that every cycle of length at most $10^{14}$ has a coordinate
   below $2^{71}$ and therefore falls into the verified basin.

### Present gap estimate

The pilot experiments give evidence only for the easiest part of item 5:
ordinary near-neutral bridges are nowhere close to flat enough.  The main proof
burden lies in items 5--7.

- Item 5 looks approachable as a new extremal problem for the exact reciprocal
  functional.
- Item 6 is plausible but may be technically substantial; low fixed range still
  leaves exponentially many words.
- Item 7 is the wall.  A $10^{14}$ theorem becomes realistic only if the flat
  class interacts with integer divisibility much more rigidly than arbitrary
  words do.

Thus the right near-term question is not yet "can we prove $10^{14}$?"  It is:

```math
\text{Does high floor force a flat class that is arithmetically much smaller
than generic bounded-discrepancy words?}
```

If the answer is yes, this becomes a coherent route.  If the answer is no, the
bridge-range phenomenon remains explanatory rather than theorem-producing.

## Feasibility Probes for Steps 5--7

The first follow-up experiments temper the optimism from the centered-range
pilot.

### Step 5: weighted loss is much smaller than range

The exact reciprocal-prefix weight can be computed around all roots by a
one-pass recurrence.  If

```math
W_i
```

denotes the reciprocal-prefix weight at root $i$, then on a fixed row it is
proportional to the coordinate $x_i$.  The recurrence is

```math
W_{i+1}
  =
\begin{cases}
W_i/2, & b_i=0,\\[4pt]
(3W_i+E)/2, & b_i=1,
\end{cases}
\qquad
E=2\left(2^{n-u\log_2 3}-1\right).
```

The helper `minimum_reciprocal_prefix_weight` implements this diagnostic.

Sampling random fixed-row words and comparing their minimum weight to the AB
minimum gives the weighted loss

```math
\log_2\frac{W_{\min,\mathrm{AB}}}{W_{\min}(b)}.
```

The results are much smaller than the centered log-walk ranges:

| row | samples | median weighted loss | $90\%$ loss | max sampled loss |
|---|---:|---:|---:|---:|
| $(65,41)$ | $500$ | $1.80$ | $2.50$ | $3.15$ |
| $(485,306)$ | $300$ | $4.23$ | $5.03$ | $5.89$ |
| $(4096,2584)$ | $120$ | $7.41$ | $8.16$ | $9.15$ |
| $(16384,10337)$ | $40$ | $9.30$ | $10.00$ | $10.61$ |
| $(65536,41348)$ | $20$ | $11.16$ | $12.17$ | $12.54$ |

All sampled words in these rows remain within the $16.95$-bit loss budget
relevant to the $10^{14}$ target.

This is a significant caveat: **large centered range does not automatically
imply enough weighted reciprocal loss.**  The reciprocal sum is dominated by
favorable parts of the bridge, so it can remain high even when the bridge has a
large excursion.

### Step 6: high-floor survivors are not yet structurally narrow

At small exact rows, the $16.95$-bit budget is completely nonrestrictive.  Even
by $(65,41)$ and through the larger sampled rows above, ordinary random
conditioned words still survive the budget.  Thus the implication

```math
\text{high floor}
\Longrightarrow
\text{near-mechanical / flat class}
```

is **not** visible at these scales.  A structural theorem may still become true
as $n$ approaches the dangerous $10^{14}$ row, but it cannot be justified from
centered-range data alone.  It would need to use the exact weighted functional,
not just discrepancy range.

The plausible revised Step 6 is therefore narrower:

```math
\text{near-optimal reciprocal-prefix weight}
\Longrightarrow
\text{structured weighted-occupation profile}.
```

That is a different and more delicate extremal problem than bounded-discrepancy
classification.

### Step 7: arithmetic still looks hostile, but not yet exploitable

The arithmetic samples show no surprise in the positive direction:

- in row $(22,13)$, every one of the $22611$ necklaces had
  $\gcd(D,\rho_0,\rho_1,\ldots)=1$;
- in row $(65,41)$, the AB word also had gcd $1$, and among $300$ random
  necklaces, $272$ had gcd $1$, $15$ had gcd $29$, $13$ had gcd $19$, and one
  had gcd $551$;
- no sampled or enumerated nontrivial word satisfied the integer-cycle
  divisibility condition.

This is consistent with divisibility being extremely hostile.  But as a proof
strategy it is not enough.  Unless Steps 5--6 reduce the survivor class to a
rigid family, the arithmetic condition is still being applied to an enormous
space.

### Revised feasibility judgment

The three-step route is coherent but not currently close.

- Step 5 remains possible, but it must be a theorem for the weighted
  reciprocal-prefix functional.  Centered range is only a rough explanatory
  statistic.
- Step 6 is not experimentally evident yet.  The $16.95$-bit survivor class may
  remain broad for a long time.
- Step 7 is the crux and only looks feasible after a much sharper Step 6.

So the right next experiment, if any, is not more random bridge sampling.  It is
an extremal search for the weighted functional:

```math
\text{Among words with weighted loss}\le R,\text{ what structural constraints
actually appear?}
```

If that class does not rapidly collapse toward a tractable language as $R$ is
lowered, the $10^{14}$ route is probably not viable without a new arithmetic
idea.
