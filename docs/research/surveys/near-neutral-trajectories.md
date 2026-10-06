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

## Pairwise Near-Return Survey

The first probe above fixes a near-neutral row and then looks for realized
integer windows in that row. A complementary survey starts from integer
excursions and asks which long windows numerically come closest to closing.

The first version is implemented by `tools/survey_integer_near_cycles.py`.
For an odd seed $s$, it follows the accelerated `3x+1` trajectory until the
first step below $s$. That step stops the excursion, but candidate endpoints
stay in the above-seed core so the small tail near the trivial cycle does not
control the result. The below-seed cutoff also keeps start shells separate:
after a trajectory drops below $s$, its later path is already part of a lower
starting echelon rather than new evidence from the shell containing $s$.

For two excursion values $x_i$ and $x_j$, with $j-i\ge32$, define

```math
g(i,j)=|x_j-x_i|,
```

```math
r(i,j)=\frac{g(i,j)}{\min(x_i,x_j)},
```

and exploratory closeness scores

```math
B(i,j)=-\log_2 r(i,j),
```

```math
Q(i,j)=B(i,j)+\log_2(j-i).
```

The raw gap $g$ keeps the literal pairwise-distance question visible. $B$
removes the scale bias. $Q$ adds a logarithmic length bonus so a comparably
close longer return outranks a short coincidence. This is not yet a
theorem-level functional; it is a candidate-ranking rule.

The initial survey deduplicates repeated windows reached from different seeds,
reports the sign of $2^n-3^u$, and cyclicizes retained parity words for a
same-row comparison with the AB word when that AB row exists. The reported AB
ratio is the observed minimum reciprocal-prefix weight divided by the AB value
in the same row, so it matches the same-row minimum-coordinate ratio.

### Exhaustive `10`-To-`15` Bit Seeds

The first scan covered all `16128` odd seeds in the `10` through `15` bit
ranges. The leading window is worth retaining even though its cyclic denominator
is negative: it is the longest and closest upward near return seen by the first
ranking.

| seed | pair | gap | relative gap | $(n,u)$ | $D$ sign | $Q$ bits | AB ratio | class |
|---:|---|---:|---:|---|---|---:|---:|---|
| $10087$ | $15131:15167$ | $36$ | $0.00238$ | $(84,53)$ | negative | $15.108$ | - | `has_00` |
| $703$ | $4511:4465$ | $46$ | $0.01030$ | $(65,41)$ | positive | $12.623$ | $0.278$ | `has_00` |
| $13503$ | $21631:21392$ | $239$ | $0.01117$ | $(65,41)$ | positive | $12.506$ | $0.508$ | `has_00` |
| $7963$ | $20159:19936$ | $223$ | $0.01119$ | $(65,41)$ | positive | $12.505$ | $0.539$ | `has_00` |
| $4255$ | $14363:14204$ | $159$ | $0.01119$ | $(65,41)$ | positive | $12.503$ | $0.273$ | `has_00` |

The positive-denominator leaders lock onto the near-critical row $(65,41)$.
They are visibly non-AB after cyclicization: they contain `00`, and the best
same-row AB rotations differ by about $18$ to $28$ bits among the leading
length-$65$ candidates. Their AB floor ratios range from roughly $0.23$ to
$0.54$ in the first page of results.

### Larger Seed Spot Check

A deterministic random sample of `2000` odd seeds from the `20` through `24`
bit ranges showed the same positive-denominator pattern. Its first five ranked
windows were again length-$65$, odd-count-$41$ windows.

| seed | pair | relative gap | $Q$ bits | AB ratio | AB Hamming |
|---:|---|---:|---:|---:|---:|
| $1669567$ | $3756527:3713716$ | $0.01153$ | $12.461$ | $0.388$ | $24$ |
| $10723839$ | $16085759:15902425$ | $0.01153$ | $12.461$ | $0.270$ | $24$ |
| $13945711$ | $47066777:46530343$ | $0.01153$ | $12.461$ | $0.236$ | $26$ |
| $9346047$ | $47314367:46775110$ | $0.01153$ | $12.461$ | $0.366$ | $24$ |
| $11627879$ | $39244094:38796815$ | $0.01153$ | $12.461$ | $0.187$ | $26$ |

The next visible sampled families include row $(46,29)$ on the positive side
and row $(38,24)$ on the negative side. The sign split is useful: this metric
is studying long near returns in integer dynamics first, with positive-cycle
filtering available as a narrower follow-up.

A focused exhaustive scan of the `262144` odd `20`-bit seeds sharpened that
picture. Its leading unique windows were all row $(84,53)$ negative-denominator
near returns, including:

| seed | pair | gap | relative gap | $Q$ bits |
|---:|---|---:|---:|---:|
| $687871$ | $37651871:37730578$ | $78707$ | $0.00209$ | $15.294$ |
| $728831$ | $9339583:9359108$ | $19525$ | $0.00209$ | $15.294$ |
| $665215$ | $9720767:9741089$ | $20322$ | $0.00209$ | $15.294$ |

This part has real row-level predictability. The small multiplicative return
error is

| row | $u\log_2 3-n$ | $|2^n-3^u|/2^n$ |
|---|---:|---:|
| $(84,53)$ | $+0.00301$ | $0.00209$ |
| $(65,41)$ | $-0.01654$ | $0.01140$ |
| $(46,29)$ | $-0.03609$ | $0.02470$ |
| $(38,24)$ | $+0.03910$ | $0.02747$ |

So larger starts do not merely make arbitrary long near returns appear. They
give more chances to realize words in row families whose power gap already
predicts a small endpoint return error. The word-level problem then begins
after row selection: which realized integer windows in a promising row keep a
good endpoint gap while also retaining enough cyclic floor to matter against
AB?

### Reading

This gives a concrete lower-end benchmark for an AB-style envelope argument:
integer windows that come numerically close to closing do not immediately look
AB-optimal after cyclicization. The first positive-denominator leaders are worse
than AB by factors of roughly $2$ to $5$ in minimum cyclic floor, while the
negative-denominator length-$84$ outlier shows that the closest long excursion
return need not sit on the positive-cycle side at all.

That benchmark is empirical and local. It does not replace the integer
divisibility condition for a true cycle, and a low AB ratio is the easy end of
the AB comparison. The harder statistic runs in the opposite direction: at a
fixed positive row, among realized long windows whose endpoint gap remains
competitive, record the **largest** cyclic AB-floor ratio. That row profile
would say how close actual near-cycle candidates can stay to the AB envelope
while also behaving like near returns.

This distinction matters for the cycle-bound program. The examples below show
that long positive near returns can be far from AB, but they do not yet give a
concrete replacement for the worst AB floor used with the verified-range bound.
To pressure that proof path, the survey must keep the adversarial top floor in
view at each row rather than retaining only the numerically closest or
lowest-floor examples.

The tool now has a cheap targeted mode for that pass. `--row N,U` checks every
realized excursion window in the requested row instead of filtering only the
best unrestricted pair, and `--workers` splits seed chunks across processes.
A first `50000`-seed `30`-bit probe with row $(149,94)$ and positive denominator
filter already found positive windows with relative gap about $0.00942$ and AB
ratios about $0.066$ to $0.164$. That is a better next stress test than
collecting many more unrestricted $(65,41)$ examples.

The next row-ladder probe pushed to larger seed shells:

- `10,000,000` sampled `40`-bit seeds found one positive row $(317,200)$
  window, several positive row $(233,147)$ windows, and no row $(401,253)$ or
  $(485,306)$ windows in the mixed positive target scan;
- a separate `5,000,000` sampled `40`-bit positive scan of rows $(401,253)$ and
  $(485,306)$ also found no retained windows;
- on the negative side, row $(168,106)$ appears easily and a separate
  `5,000,000` sampled `40`-bit scan of row $(252,159)$ found four windows.

Thus the current quick-probe frontier is row $(317,200)$ on the positive side
and row $(252,159)$ on the negative side. Better power-gap rows exist farther
out, especially positive rows $(401,253)$ and $(485,306)$, but the sampled
above-seed excursion supply becomes the bottleneck before the row arithmetic
does.

### AB-First Row Profiles

The first adversarial check reran positive rows with the target-row scanner
ranked by AB floor ratio rather than endpoint-return score. This still records
the return quality of the retained high-floor window. AB-first scans should run
one target row at a time so a more common shorter row does not hide a rarer
longer row from the same seed.

| row | seed shell | seeds | matched seed excursions | best-return leader AB ratio | AB-first leader AB ratio | leader relative gap |
|---|---|---:|---:|---:|---:|---:|
| $(65,41)$ | exact `20` bit | $262144$ | $629$ | $0.501$ | $0.598$ | $0.01152$ |
| $(149,94)$ | sampled `30` bit | $2000000$ | $90$ | $0.237$ | $0.354$ | $0.00942$ |
| $(233,147)$ | sampled `40` bit | $10000000$ | $15$ | $0.161$ | $0.199$ | $0.00731$ |
| $(317,200)$ | sampled `40` bit | $10000000$ | $1$ | $0.060$ | $0.060$ | $0.00521$ |

The first three rows show why the AB-first statistic is needed. On a fixed row,
the retained windows have nearly the same row-level return gap at the precision
shown, yet AB-first ranking finds a materially higher cyclic floor than the
best-return leader. Low-floor near returns alone therefore overstate the
empirical penalty against AB.

The same table still points in a useful direction. The observed high-floor
frontier falls from about $0.60$ at row $(65,41)$ to about $0.20$ at row
$(233,147)$ in these shells, and the only row $(317,200)$ candidate found is
far lower. That is not yet a length law: the longer-row sample is supply-limited
and the row $(317,200)$ entry is a single witness. The next profile should
separate candidate count from the AB frontier before assigning the falloff to
integer admissibility itself.

The scanner now has `--profile` for that separation. In AB-first mode the
profile sample is the highest-floor retained target-row window from each
matched seed excursion, not only the bounded top table printed afterward. The
profile also reports the number of seed excursions whose above-seed core is
long enough to host the target row at all.

| row | shell | matched seed excursions | AB ratio q50 | AB ratio q90 | AB ratio max |
|---|---|---:|---:|---:|---:|
| $(65,41)$ | exact `20` bit | $629$ | $0.345$ | $0.484$ | $0.598$ |
| $(149,94)$ | sampled `30` bit, $2000000$ | $90$ | $0.176$ | $0.269$ | $0.354$ |
| $(233,147)$ | first sampled `40`-bit shell, $10000000$ | $15$ | $0.143$ | $0.174$ | $0.199$ |
| $(233,147)$ | four sampled `40`-bit shells, $40000000$ total | $42$ | $0.137$ | $0.199$ | $0.275$ |

The row $(233,147)$ replication matters. Three additional independent
`10,000,000`-seed `40`-bit shells gave $10$, $8$, and $9$ matched excursions;
their maxima were $0.275$, $0.226$, and $0.165$. Thus the single-shell
$0.199$ frontier is not stable, but the replicated row-$233$ distribution is
still below the row-$(149,94)$ profile at the median, $90\%$ quantile, and
maximum in the samples above.

The next positive frontier row has not reached that profile regime. After the
original one-hit `40`-bit shell for row $(317,200)$, three more independent
`10,000,000`-seed `40`-bit shells and one `10,000,000`-seed `50`-bit shell
found no additional matched seed excursions. The immediate weakness is no
longer the AB statistic there; it is the above-seed excursion supply used by
this survey. The supply counter makes that precise in the first comparison:
the first row-$(233,147)$ shell had $15$ above-seed excursions long enough to
host the target row and $15$ matches, the original row-$(317,200)$ shell had
$1$ eligible excursion and $1$ match, and a fresh row-$(317,200)$ shell had
neither.

There is a separate fixed-floor experiment available through `--floor-bits`.
That keeps large trajectory tails above $2^k$ after a seed drops below its own
starting value. It may help study long row windows at a controlled value scale,
but it changes the sample from a start-shell excursion survey to a fixed-core
trajectory-window survey. It should be compared separately rather than used to
inflate the above-seed supply statistic. A first side check with `40`-bit
starts and a $2^{30}$ floor found $32$ row-$(317,200)$ matches with AB-ratio
median about $0.089$ and maximum about $0.187$; under the same side-check
rule row $(233,147)$ had $643$ matches, median about $0.115$, and maximum
about $0.315$.

### Row-Level Question

The row ladder has predictive value for search. Rows with small
$|2^n-3^u|/2^n$ are the first place to look for long near returns, and their
sign separates the positive-cycle side from the closest negative examples seen
so far. That is weaker than a row exclusion rule. For a realized integer window,
the endpoint mismatch combines the multiplicative row error with the additive
cyclic numerator contribution, so an unfavorable multiplicative row can still
be partly corrected by word placement and starting scale.

The theoretical question worth keeping attached to this experiment is therefore
specific: can the affine return-error formula, together with extremal bounds on
the additive term available from the AB or cyclic quotient program, rule out
some rows as long near-cycle candidates at the scales relevant to the
verified-range bound? If not, row targeting remains a probability-guided search
strategy rather than a theorem-level speedup.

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

The earlier constrained-minimax experiments in `../hercher/hercher2.md` already suggest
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
block hierarchy already seen in `../hercher/hercher2.md`: long one-runs and long zero-runs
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

- in row $(22,13)$, every one of the $22610$ necklaces had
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

### Step 7a: high floor versus cokernel absorption

The first direct compatibility probe is now `tools/probe_floor_cokernel.py`.
It buckets fixed-row words by AB-floor ratio and measures how much of the cyclic
cokernel denominator is absorbed:

```math
g(b)=\gcd(D(n,u),\rho_0(b)),
\qquad
\text{missing}(b)=D/g(b).
```

The rooted gcd is enough because cyclic rotations multiply $\rho_k$ by units
modulo the odd denominator, so the gcd is rotation-invariant.

Exact primitive rows through the small composite-denominator tests give a
tentative but not decisive signal:

- row $(18,11)$: all `1768` primitive necklaces have `162` nontrivial
  absorptions, but the `15` words with floor ratio at least `0.9` have none;
- row $(23,14)$: all `35530` primitive necklaces have `455` nontrivial
  absorptions, but the `49` words with floor ratio at least `0.9` have none;
- row $(20,12)$: the high-floor bucket loses the large `1753` absorption seen
  in the full row, but still has one small `5` absorption among the top words;
- row $(24,15)$: the high-floor bucket retains only the small factor `13`, not
  the rare large `186793` absorption visible in the full row.

A sampled larger-row check is consistent with caution rather than proof:
random fixed-row samples on $(65,41)$, $(149,94)$, and $(233,147)$ show no exact
hits, and the highest-floor samples mostly have no better absorption than the
ambient row.  This is the right shape for a cycle-length-facing probe, but the
current evidence is only a lead:

```math
\text{high floor}
\quad\text{may be incompatible with large cokernel absorption,}
```

not yet a theorem.  The next useful version should condition much closer to the
dangerous-row floor threshold and compare against same-size high-floor baselines
rather than raw fixed-row samples.

The follow-up tool is `tools/probe_cycle_candidate_frontier.py`.  It keeps
several candidate selectors side by side instead of using one hard floor
cutoff:

- top floor;
- top cokernel absorption;
- top combined pressure score;
- large-factor absorbers;
- Pareto frontier for floor, absorption, and pressure.

This is a better search target because a possible dangerous cycle would have to
survive a tradeoff, not merely look good on one axis.  The first frontier run
sharpens the compatibility signal:

- rows $(18,11)$ and $(23,14)$: top-floor and top-absorption lists are
  disjoint;
- row $(20,12)$: the Pareto frontier contains both an AB-like high-floor word
  and a `1753`-absorbing word, but they are different words;
- row $(24,15)$: the unique large-factor absorber has floor ratio about
  `0.411`, far below the top-floor fringe;
- sampled rows $(65,41)$ and $(149,94)$: the same pattern persists, with
  pressure mostly following absorption.

The sharper working reading is:

```math
\text{large cokernel absorption and near-AB floor are usually competing objectives.}
```

Old aggregate residue scans are not the right artifact to revisit for this
question.  The valuable retroactive pass is to re-score retained candidate words
from integer near-return tables, generalized `mx+d` hit tables, and obstruction
top lists on these frontier axes.

The integer near-return retroactive pass is now reproducible through
`tools/rescore_integer_near_cycle_frontiers.py`.  The old reports only stored
truncated word text, but they stored enough endpoint data to replay the exact
trajectory windows from `(seed, endpoint values)` or `(seed, endpoint indices)`.
The deduplicated row totals from the first rescore are:

| row | retained windows | floor range | absorbed-bit range | max gcd |
|---|---:|---:|---:|---:|
| $(65,41)$ | `38` | `0.376/0.516/0.598` | `0.00/0.00/4.86` | `29` |
| $(149,94)$ | `94` | `0.066/0.180/0.354` | `0.00/0.00/8.42` | `343` |
| $(233,147)$ | `80` | `0.038/0.163/0.315` | `0.00/0.00/2.32` | `5` |
| $(317,200)$ | `31` | `0.046/0.095/0.187` | `0.00/0.00/0.00` | `1` |

This weakens the case for integer near-return mining as a cokernel frontier.
The best AB-ranked `(65,41)` windows have no absorption at all; the weighted
variant finds `gcd=29`, but at lower floor and no better than the same-row
random baseline.  The `(149,94)` `gcd=343` hit is visible, but it is also within
the random same-size baseline envelope.  The larger positive rows are worse:
row $(233,147)$ only absorbs the factor `5`, and row $(317,200)$ absorbs
nothing in the retained windows.

The updated interpretation is:

```math
\text{near integer return selects Diophantine row closeness, not cokernel compatibility.}
```

So the retroactive pass does not produce a new cycle-length obstruction.  It
does, however, validate the frontier-score diagnostic: if a future search finds
large absorption and high floor together, it should stand out sharply from these
near-return cohorts.

The first explicit search probe is `tools/search_cycle_frontier.py`.  It keeps
the same combined floor/cokernel metrics but changes the search question from
ambient ranking to bounded-loss discovery:

```math
\text{within floor ratio } \ge 2^{-R},\text{ how much of }D\text{ can be absorbed?}
```

The first small runs used random fixed-row words, AB-shell mutations, and a
pressure-ranked mutation beam.  On row $(233,147)$, random sampling found
`gcd=5` at floor `0.323`, while an `8`-swap AB shell found the same absorption
at floor `0.711`.  On row $(317,200)$, random sampling found `gcd=2593` only at
floor `0.061`; the AB shell found `gcd=6791` at floor `0.139`, and the beam
found `gcd=2593` at floor `0.295`.

This is not yet a positive cycle signal, but it is a better search protocol:
protect floor by a loss cap, then hunt absorption inside that shell.  The next
version should target factors of $D$ directly rather than waiting for random
absorption, because scalar pressure alone can still reward low-floor factor
hits too strongly.

The factor-targeted follow-up is `tools/profile_rho_absorption_shells.py`.  It
asks a narrower question inside each floor shell: for a fixed factor $q\mid D$,
how often does the rooted numerator satisfy $\rho\equiv 0\pmod q$?  This
separates two effects that were conflated in the scalar frontier score:

1. whether a structured shell makes factor absorption more likely; and
2. whether it simply keeps the same rare absorption events at a much higher
   floor.

The first larger calibration keeps positional samples rather than canonical
necklaces, because canonicalization is too expensive at rows of length
`401`--`485` for broad shell profiling.

| row | factor $q$ | source | cap | retained | hits | rate/random | best hit floor |
|---:|---:|---|---:|---:|---:|---:|---:|
| $(401,253)$ | `53` | random | $4$ bits | `2415` | `44` | `0.97` | `0.186` |
| $(401,253)$ | `53` | AB shell, `4` swaps | $1$ bit | `1070` | `23` | `1.14` | `0.820` |
| $(401,253)$ | `53` | AB shell, `8` swaps | $4$ bits | `4994` | `96` | `1.02` | `0.475` |
| $(485,306)$ | `929` | random | $4$ bits | `6607` | `6` | `0.84` | `0.103` |
| $(485,306)$ | `929` | AB shell, `4` swaps | $1$ bit | `4216` | `4` | `0.88` | `0.623` |
| $(485,306)$ | `929` | AB shell, `8` swaps | $1$ bit | `743` | `1` | `1.25` | `0.603` |
| $(485,306)$ | `929` | AB shell, `12` swaps | $2$ bits | `5034` | `8` | `1.48` | `0.391` |

The interpretation is mostly negative for a direct residue-bias program.  The
observed $\rho\bmod q$ distributions are close to uniform; at $20{,}000$ samples
for row $(485,306)$, the full-residue counts cover all `929` classes in the
large shells and the hit rates are within ordinary sampling noise of `1/q`.
The signal that survives is different: AB-local shells are materially better at
finding **high-floor** representatives of rare factor hits.  For example, the
row $(485,306)$ random hit for `929` appears at floor `0.103`, while the best
AB-shell hits in the same run appear around floors `0.603` and `0.623`.

So the current best reading is:

```math
\text{AB-local search preserves floor while sampling nearly random } \rho\bmod q.
```

That is still useful for search, because cycle candidates require both high
floor and absorption.  But it weakens the hope that AB-like structure alone
creates a strong modular bias in $\rho$ against chosen factors of $D$.

Small exact rows give the same warning in a cleaner setting.  Running
`tools/profile_rho_absorption_shells.py --exact --primitive-only` over complete
primitive necklace spaces for rows $(18,11)$, $(20,12)$, $(23,14)$, and
$(24,15)$ shows that small-prime factor hits are almost exactly at the random
rate inside high-floor shells.  The large factors are rarer and sometimes
overrepresented in the finite table, but they are not top-floor phenomena:

| row | large factor | exact large-factor hits | best large-factor floor | top-floor overlap |
|---:|---:|---:|---:|---:|
| $(18,11)$ | `7727` | `0` | - | none |
| $(20,12)$ | `1753` | `2` | `0.543` | no top-12 overlap |
| $(23,14)$ | `45641` | `2` | `0.558` | no top-12 overlap |
| $(24,15)$ | `186793` | `1` | `0.411` | no top-12 overlap |

The complete frontier tables sharpen the same point.  In these rows the
top-floor set and top-absorption set are usually disjoint, while the Pareto set
keeps only a few witnesses: the AB-like top-floor word, a high-floor small-prime
absorber if one exists, and the rare large-factor absorber.  This makes small
rows useful as calibration data, but not as evidence that high floor predicts
large cokernel absorption.

The profiler now reports the binomial z-score for zero hits against the
random-residue baseline.  This gives a concrete reading of "little bias":
effect sizes near `0` mean the observed count is within ordinary fluctuation of
`N/q`.  In the exact small-row calibration, the small-prime channels are mostly
well under `|z|=1`, with the largest small-prime drift around `z=2.35` for
row $(20,12)$ modulo `5`.  The rare large-factor rate ratios look larger, but
their expected counts are often below `1`, so their z-scores remain modest
(`1.38` for row $(23,14)$ modulo `45641`, `1.31` for row $(24,15)$ modulo
`186793`).

The larger sampled row $(485,306)$ modulo `929` gives the same practical
answer.  With `20,000` random samples and `20,000` samples in each AB shell,
all observed hit z-scores stayed between about `-0.90` and `1.11`.  In the same
run, the best random factor hit had floor `0.103`, while AB-shell hits reached
floors `0.603` and `0.623`.  So "little bias" currently means:

```math
\text{modular hit counts stay at noise-level, while floor conditioning changes
candidate quality by large factors.}
```

The active search refinement is therefore cap-aware Pareto harvesting.  Instead
of relying only on global pressure, `tools/search_cycle_frontier.py` now forces
the Pareto candidate pool to retain the best absorber under each explicit
floor-loss cap.  This is a small but important change: the objects we want to
study are not necessarily global top-floor or global top-absorption words; they
are the few witnesses that survive a chosen bounded-loss regime.

A quick row-$(317,200)$ calibration illustrates the point.  With `8,000`
random samples, `8,000` AB-shell samples, and a small beam:

| stream | best nontrivial floor/gcd | structure |
|---|---:|---|
| random | floor `0.061`, `gcd=2593` | `69` blocks, `+0=48`, range `19.01` |
| AB shell | floor `0.422`, `gcd=2593` | `108` blocks, `+0=9`, range `6.12` |
| AB shell | floor `0.158`, `gcd=6791` | `108` blocks, `+0=9`, range `7.82` |
| beam | floor `0.180`, `gcd=6791` | `106` blocks, `+0=11`, range `7.78` |

This is not a stronger residue-bias signal.  It is a better way to collect
study objects: AB-local candidates can carry the same or better factor
absorption as random candidates while staying much closer to the mechanical
floor geometry.  The current frontier to inspect is the tiny set of cap-aware
Pareto witnesses, especially repeated factor hits such as `2593` and `6791`
across AB-shell and beam streams.

The next local test is `tools/profile_pareto_neighborhoods.py`.  It discovers a
high-floor factor witness, then profiles all one-swap neighbors and sampled
multi-swap neighborhoods.  On row $(317,200)$ the two main factors behave as
sparse hits inside a structured high-floor basin, not as broad modular clusters:

| factor | witness floor | one-swap hits / expected | one-swap best hit floor | sampled multi-swap behavior |
|---:|---:|---:|---:|---|
| `2593` | `0.634` | `6 / 9.02`, `z=-1.01` | `0.683` | `2`-swap `11 / 7.71`, `z=1.18`; `3`-swap `5 / 7.71`, `z=-0.98` |
| `6791` | `0.532` | `3 / 3.45`, `z=-0.24` | `0.509` | `2`-swap `4 / 2.95`, `z=0.61`; `3`-swap `2 / 2.95`, `z=-0.55` |

This clarifies the current positive signal.  The factor condition itself still
looks random at local scale, but nearby hits can retain floor ratios around
`0.5`--`0.68`.  So the object worth studying is not a residue-rich cluster; it
is a mechanical neighborhood in which rare random-looking hits, when they occur,
are geometrically much better conditioned than ambient fixed-row hits.

`tools/catalog_pareto_witnesses.py` now collects those witnesses into a common
table and can append replayed integer near-return windows from saved reports.
This gives the first direct carry-back comparison between the rational word
frontier and actual integer windows.

The first catalog pass on rows $(233,147)$ and $(317,200)$ used `8,000` random
samples, `8,000` AB-shell samples, a small beam, and the saved integer reports
`profile_row_233_147_40bit_ab_seed_20260523.md` and
`profile_row_317_200_40bit_floor30_ab_seed_20260526.md`.  The contrast is
sharp:

| row | source | best floor with absorption | max gcd | typical shape |
|---:|---|---:|---:|---|
| $(233,147)$ | searched AB shell | `0.742` | `5` | `81` blocks, `+0=5`, range `4.65` |
| $(233,147)$ | integer windows | `0.138` with `gcd=5`; best floor `0.226` has no absorption | `5` | about `50`--`62` blocks, `+0=24`--`36`, range up to `20.03` |
| $(317,200)$ | searched AB shell | `0.352` | `2593` | `108` blocks, `+0=9`, range `6.33` |
| $(317,200)$ | searched random | `0.089` | `6791` | `72` blocks, `+0=45`, range `14.03` |
| $(317,200)$ | integer windows | none with nontrivial absorption in this report; best floor `0.187` has `gcd=1` | `1` | about `68`--`85` blocks, `+0=32`--`49`, range `9.25`--`19.25` |

This is useful negative carry-back evidence.  Integer near-return mining is
currently selecting row closeness and actual trajectory supply, but it is not
landing in the high-floor sparse-absorber template found by direct word search.
For cycle-length bounding, that suggests a possible two-filter picture:

```math
\text{dangerous cycle word}
\Rightarrow
\text{near-neutral row}
\cap
\text{high-floor mechanical geometry}
\cap
\text{rare cokernel absorption.}
```

The current integer probes hit the first condition and sometimes the row-level
near-return quality, but not the last two together.

The direct parity-cylinder carry-back probe is
`tools/profile_parity_cylinders.py`.  For a finite word $b$, it computes the
unique residue class modulo $2^n$ that realizes that exact parity word, then
compares that integer cylinder with the rational fixed point $\rho(b)/D(n,u)$.
This is the right concrete test because every finite word is realizable by
some integer, but usually only in a very remote residue class.

The first two searched Pareto witnesses show the issue clearly:

| row | witness | rational fixed point scale | nearest cylinder start scale | relative endpoint gap |
|---:|---|---:|---:|---:|
| $(233,147)$ | AB-shell `gcd=5`, floor `0.782` | about `2^12` | `229` bits | `0.00731325` |
| $(317,200)$ | AB-shell `gcd=2593`, floor `0.381` | about `2^12` | `317` bits | `0.00521204` |

So the good rational word witnesses are integer-realizable, but their realizing
integer cylinders are nowhere near the rational fixed point.  The resulting
integer segment has a near-return gap essentially controlled by the row
multiplier $3^u/2^n$, not by closeness to the rational cycle point.  This
explains why integer near-return mining recovers the row-quality signal but
does not automatically recover the high-floor/cokernel Pareto signal.

### Notebook-Mining Check: Parity, Rho, and Cosets

A quick scan of the older parity and rho notebooks shows that this carry-back
picture was present in earlier form, but under a different emphasis:

- `notebooks/nb parity ratios/parity_ratios*.ipynb` empirically studies the
  first $2^n$ parity cylinders.  The core observation is the expected binomial
  count profile by one-ratio: over a complete layer modulo $2^n$, finite parity
  words are supplied exactly as cylinder classes, so row supply at fixed length
  starts from a binomial / parity-cylinder baseline.
- `notebooks/nb sequence parity/sequence_parity*.ipynb` visualizes local blocks
  of integer starts and their parity sequences.  This is the older visual form
  of the same statement: nearby starts organize into regular parity-cylinder
  neighborhoods, even though longer trajectory behavior looks noisy.
- `notebooks/nb rho functions/r_func2.ipynb` studies the noncyclic endpoint
  equation `2^n*x_f - 3^u*x_s = r`.  The stable residual-sum convention has
  partly moved into `collatz.cycles.reverse_residue_terms` and
  `reverse_residue_sum`, but the Diophantine endpoint helpers remain
  notebook-local.  This is directly relevant to row-supply decomposition,
  because it separates endpoint near-return arithmetic from cyclic
  $D\mid\rho$ absorption.
- `notebooks/nb symbolic cosets/*.ipynb` packages parity cylinders as affine
  coset expansions.  That is the older symbolic-coset version of
  `tools/profile_parity_cylinders.py`: every finite word is reachable in
  $\mathbb Z$, but the realizing residue class modulo $2^n$ can be far from
  the rational fixed point.

The recovered lesson is that priority 4 should not ask whether a searched word
is integer-realizable; it always is.  It should decompose integer supply into:

```math
\text{row frequency}
\quad+\quad
\text{cylinder location relative to }\rho/D
\quad+\quad
\text{floor geometry}
\quad+\quad
\text{cokernel absorption}.
```

`tools/decompose_integer_row_supply.py` now implements this decomposition for
saved integer near-return reports.  It reports report-level row supply
(`matched seed excursions / seeds`), then for usable windows prints relative
near-return gap, AB floor, absorbed bits, start scale, rational fixed-point
scale, and cylinder distance from $\rho/D$.

First pass on the current positive-row reports:

| row | report | supply rate | floor min/med/max | max gcd | start bits | fixed-point bits | cylinder gap bits |
|---:|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `profile_row_233_147_40bit_ab_seed_20260523.md` | `8e-07` | `0.083/0.147/0.226` | `5` | `40.0/43.5/46.0` | `9.3/11.1/12.6` | `39.6/43.1/46.0` |
| $(317,200)$ | `profile_row_317_200_40bit_floor30_ab_seed_20260526.md` | `3.2e-06` | `0.046/0.096/0.187` | `1` | `32.0/38.0/44.0` | `9.9/13.9/18.8` | `31.5/37.3/43.1` |

This reinforces the current picture: integer near-return windows are supplied
rarely, their realized starts are far from the rational fixed point, and the
supplied words do not yet combine high floor with cokernel absorption.

## Sixteen-Bit Return Target

The pure integer near-return quality target is now

```math
Q_{\log}(x,b)
=-\log_2\left(\frac{|T_b(x)-x|}{\min(x,T_b(x))}\right).
```

The existing reports can be rescored directly with
`tools/summarize_integer_return_quality.py`.  On all saved integer near-return
reports through the first return-ranked hunt, the summary is:

| records | $Q_{\log} \ge 16$ hits | best $Q_{\log}$ | best row |
|---:|---:|---:|---:|
| `272` | `0` | `7.584` | $(317,200)$ |

The return-ranked scan
`hunt_16bit_rows_317_401_485_40_52_1m_seed_20260528.md` also found only the
known $(317,200)$ row plateau.  The best relative gap is about `0.00521204`,
which is not a special word-level improvement; it is essentially the
large-lift row quality for $(317,200)$.

This exposes an important distinction.  For a positive row and a fixed parity
cylinder, large lifts satisfy

```math
\frac{|T_b(x)-x|}{\min(x,T_b(x))}
\longrightarrow
\frac{D/2^n}{1-D/2^n}.
```

So `16` return bits are **row-level possible** once the positive row is close
enough to $2^n \approx 3^u$.  The tool `tools/scan_near_critical_rows.py`
computes this without huge integer powers.  Up to `100000` odd steps, the first
rows near the target are:

| row | asymptotic return bits |
|---:|---:|
| $(24727,15601)$ | `15.746` |
| $(75235,47468)$ | `16.481` |
| $(125743,79335)$ | `18.058` |

A small feasibility scan,
`hunt_16bit_rows_24727_75235_60_90_20k_seed_20260529.md`, sampled `20000`
starts between `60` and `90` bits with `max_steps=80000` and found no eligible
windows in rows $(24727,15601)$ or $(75235,47468)$.  In fact, no sampled
trajectory stayed above the floor long enough to expose those target rows.

The first trajectory-mining beam is `tools/beam_search_row_supply.py`.  It does
not optimize words directly.  It optimizes integer seeds for survival above a
floor, prefix progress toward target rows, and only then pure return quality if
a full target-row window is actually present.  This is a deliberately small
version of the "search for supplied structure in $Z$" program.

Two smoke probes set expectations:

| target rows | seed bits | floor | best survival | best target progress | full target hit |
|---|---:|---:|---:|---:|---:|
| $(317,200)$ | `41:52` | `2^40` | `193` | `0.609` | `0` |
| $(24727,15601)$, $(75235,47468)$ | `61:90` | `2^60` | `473` | `0.019` | `0` |

This does not prove scarcity, but it is a useful calibration.  For the
16-bit-capable rows, the first bottleneck is not return quality among supplied
windows; it is reaching even a few percent of the shorter target row before the
trajectory drops below the floor.

The next reverse-direction prototype is `tools/backward_tree_row_supply.py`.
It follows the same accelerated inverse convention used by `collatz.ctree` and
the tree notebooks: every node has the even preimage $2x$, and has the odd
preimage $(2x-1)/3$ only when integral.  The relevant notebook cluster is:
`notebooks/nb trees/*`, `notebooks/coll_extension.ipynb`,
`notebooks/branch_point_explore.ipynb`, and the AB graph/tree notebooks.  Those
are mostly display/tree exploration artifacts; the new tool keeps only the
search kernel and records row progress.

Reverse calibration separates two facts:

| probe | terminal policy | result |
|---|---|---|
| $(317,200)$, random terminals `41:52`, floor `2^40` | sampled terminal roots | beam died at depth `284`, before full row supply |
| $(317,200)$, known terminal `55375214159`, floor `2^30` | saved endpoint supplied | reconstructed depth `317`, `u=200`, $Q_{\log}=7.584$ |
| $(24727,15601)$ / $(75235,47468)$, random terminals `61:90`, floor `2^60` | sampled terminal roots | reached depth `2000`, progress `0.0809`, no hit |

The known-terminal result is important: the reverse beam can preserve an actual
integer near-return path when the right endpoint is present.  The random-root
results show a different bottleneck.  Reverse search can maintain above-floor
paths much longer than forward mutation, but unless endpoint scale is controlled
it tends to let the start drift far away from the terminal; the long-row probe
had very negative return quality despite decent row-ratio tracking.  Thus the
next reverse constraint has to couple row-ratio survival with endpoint scale,
not merely grow long preimage branches.

`tools/backward_tree_row_supply.py` now supports that explicit coupling with
`--max-scale-drift-bits`, pruning paths once
$|\log_2 x_{\text{start}}-\log_2 x_{\text{end}}|$ exceeds a budget.  This is a
prefix constraint, so it is stronger than only requiring a final near return.
Calibration on the known $(317,200)$ endpoint shows that the saved lower-row
near-return path needs a nontrivial allowance: budgets `2` and `4` bits prune
it, while `8` bits preserves the full depth-`317`, $u=200$, $Q_{\log}=7.584$
path.  This `8`-bit number is a lower-row calibration only; larger rows may
well need larger transient scale excursions.

Applying the same scale-control idea to random terminal roots gives a sharper
negative result:

| target rows | scale-drift budget | best depth | best progress | comment |
|---|---:|---:|---:|---|
| $(317,200)$ | `8` bits | `93` | `0.293` | far below full row |
| $(24727,15601)$ / $(75235,47468)$ | `8` bits | `123` | `0.0050` | very early stop |
| $(24727,15601)$ / $(75235,47468)$ | `16` bits | `214` | `0.0087` | drift budget mostly converts into depth |
| $(24727,15601)$ / $(75235,47468)$ | `32` bits | `467` | `0.0189` | still far below target |
| $(24727,15601)$ / $(75235,47468)$ | `64` bits | `894` | `0.0362` | scale separation dominates |
| $(24727,15601)$ / $(75235,47468)$ | `128` bits | `1844` | `0.0746` | still far below target |

This suggests the reverse-tree bottleneck is not just "can we grow long
branches?"  We can.  The constrained question is whether we can grow long
near-critical branches while keeping endpoint scale close enough to support a
near return.  Under the current simple beam, scale-controlled random terminals
fall off extremely early unless the drift budget is allowed to become enormous.
At larger budgets the best depth grows, but the reported $Q_{\log}$ is roughly
the negative scale separation; the search is buying row progress by losing the
near-return condition.

### M-cycle / $Q_{\text{odd}}$ bridge probes

The first direct bridge probe is `tools/probe_mcycle_qodd_bridge.py`.  It does
not implement Hercher's full residue-class computation.  It records the
quantities already available in this project side by side: $Q_{\text{odd}}$
row potential, AB envelope scale, AB local-minimum count, Hercher's coarse
thresholds, normalized reciprocal load on computable rows, and cokernel
absorption.

The row-level comparison is clarifying:

| row | asymptotic $Q_{\log}$ | AB envelope bits | AB local minima | $m\ge92$ | $K>1.375\cdot10^{11}$ |
|---:|---:|---:|---:|---:|---:|
| $(317,200)$ | `7.584` | `13.647` | `117` | `1` | `0` |
| $(24727,15601)$ | `15.746` | `28.091` | `9126` | `1` | `0` |
| $(75235,47468)$ | `16.481` | `30.431` | `27767` | `1` | `0` |
| $(217976794617,137528045312)$ | `40.017` | `75.433` | `80448749305` | `1` | `1` |

So the coarse local-minimum threshold is already satisfied by rows much smaller
than the Hercher/Barina odd-count threshold.  The strong m-cycle exclusion is
not visible in $m\ge92$ alone, nor in Q-row near-return potential.  It lives in
the deeper integer-admissibility and residue computation.

Exact small-row reciprocal-load contrasts reinforce the same point.  With load
cap `2/3`, primitive-necklace survivors remain numerous and retain a high
fraction of the AB floor:

| row | primitive necklaces | AB load | cap survivors | best cap floor | best cap gcd bits |
|---:|---:|---:|---:|---:|---:|
| $(8,5)$ | `7` | `0.771` | `4` | `0.812` | `0.000` |
| $(10,6)$ | `20` | `0.805` | `18` | `0.823` | `0.000` |
| $(15,9)$ | `333` | `0.805` | `324` | `0.824` | `2.322` |

This is a weak filter by itself.  It captures a Hercher-facing tension between
floor and reciprocal load, but not anything close to the full integer-cycle
admissibility obstruction.

The exact reverse-tree panel `tools/exact_reverse_tree_scale_panel.py` gives a
small non-beam control for the endpoint-scale invariant.  Enumerating the
accelerated reverse tree from terminal `17` through depth `18` shows that
row-balanced reverse states appear, but their endpoint scale drift is already
several bits even at these small depths; the reported $Q_{\log}$ mostly tracks
that drift.  This supports the same conclusion as the beam probes: row balance
without endpoint-scale control is too weak, while endpoint-scale control is a
genuine integer-dynamical constraint not currently expressed by the rational
row/cokernel diagnostics.

The more useful first-step profiler is
`tools/profile_hercher_integer_windows.py`.  It starts from actual replayed
integer windows and measures them in Hercher-adjacent coordinates:

- block variables $(m,K,L)$ through cyclic run pairs $(k_i,\ell_i)$;
- maximum odd-run and zero-run lengths;
- actual reciprocal load over the integer iterates;
- rational reciprocal load from the associated $Q_{\text{odd}}$ cycle profile;
- affine residual $\rho(b)-D(n,u)x$ and residual scale
  $|\rho-Dx|/2^n$;
- $Q_{\log}$, floor ratio, and cokernel absorption.

On the current positive near-return reports, the profile is much more aligned
with the Hercher question than the row-level table:

| cohort | row | $Q_{\log}$ | $m$ range | max $k_i$ | max $\ell_i$ | residual$/2^n$ bits | floor |
|---|---:|---:|---:|---:|---:|---:|---:|
| row-65 retained windows | $(65,41)$ | `6.439` | `14/16/20` | `4/6/11` | `2/3/5` | `13.2/14.7/17.4` | `0.376/0.550/0.598` |
| row-233 retained windows | $(233,147)$ | `7.095` | `48/56/64` | `6/10/24` | `3/5/8` | `24.7/35.1/39.7` | `0.038/0.143/0.315` |
| row-317 retained windows | $(317,200)$ | `7.584` | `68/73/85` | `8/10/18` | `3/5/8` | `23.9/29.7/36.5` | `0.046/0.096/0.187` |

This is the first genuinely Hercher-shaped signal in the recent integer data.
The supplied positive near-return windows have $m$ well below `92`, even where
the AB row itself would have enough local minima.  That does not apply Hercher's
cycle theorem to near returns, but it shows why a row-level $Q_{\text{odd}}$
view is too permissive: natural integer near returns are supplied by block
structures that look inadmissible as nontrivial closed-cycle patterns before
the deeper residue computation even begins.

The target is therefore sharper than "find a `16`-bit near return."  Such
returns exist constructively in sufficiently close rows by taking large parity
cylinder lifts.  The hard integer-dynamics question is **supply**: can natural
integer excursions expose those very long near-critical rows at any tractable
scale, and if so do the supplied words have additional floor or cokernel
structure?

## Near-Cycle Reading After The Integer Survey

The integer near-return survey adds a useful standalone picture even if it does
not yet improve the AB finite bound.

1. Long pairwise near returns organize first by Diophantine rows where
   $|2^n-3^u|/2^n$ is small. The integer trajectory problem is then to ask
   which promising rows are actually supplied by large excursion windows.
2. Positive and negative denominator rows behave as distinct frontiers. The
   close row $(84,53)$ is a strong negative-side witness, while the positive
   ladder currently reaches rows $(65,41)$, $(149,94)$, $(233,147)$, and a
   sparse row $(317,200)$ witness.
3. On a fixed target row, good retained windows have return gaps that are nearly
   row-determined at the visible precision. The AB-floor variation is therefore
   a second coordinate, not a proxy for return closeness.
4. For longer positive rows in the above-seed survey, excursion supply becomes
   the first scarcity. Row $(317,200)$ is currently too sparse for a stable
   AB-floor profile under that start-shell rule.

The same work clarifies the AB-facing negative result. Marginal word-frequency
constraints are too weak for a new AB + $2^{71}$ cycle bound. Long runs or
positive extra-zero density can be absorbed by larger balanced block alphabets,
and large centered range does not automatically impose enough loss on the exact
reciprocal-prefix functional. A useful replacement statement would have to
force a **weighted** drop in that functional.

That points to a practical next experiment. Build controlled defect families
around mechanical / AB words and measure which drop patterns actually lower
minimum reciprocal-prefix weight:

- uncompensated long zero-runs;
- compensated long blocks with immediate recovery;
- delayed recovery after a drop;
- distributed smaller descents;
- cyclic-root dependence of the resulting loss.

The output should be a small weighted-loss calculus for defects: which local
actions are harmless, which are expensive, and whether separated losses combine
in a usable way. That survivor geometry is the right class to pass to arithmetic
tests on $\rho$ modulo $D$.

## Weighted Defect Pilot Around AB

The first controlled pass is implemented by
`tools/probe_weighted_drop_defects.py`.  It perturbs the AB word in a fixed row
and keeps the exact weighted loss

```math
\log_2\frac{W_{\min,\mathrm{AB}}}{W_{\min}(b)}
```

next to centered range.  The first experiment surfaces a distinction that the
range pilot missed.

### Single and stacked local defects

One arbitrary one-zero swap away from AB is a small weighted event even when it
creates visible outer defects.  Exhaustive scans through row $(485,306)$ and a
sample at row $(4096,2584)$ gave:

| row | one-swap mode | max weighted loss | max centered range |
|---|---|---:|---:|
| $(65,41)$ | exhaustive | $1.408$ | $3.146$ |
| $(149,94)$ | exhaustive | $1.505$ | $3.159$ |
| $(233,147)$ | exhaustive | $1.533$ | $3.163$ |
| $(485,306)$ | exhaustive | $1.560$ | $3.167$ |
| $(4096,2584)$ | $12000$ sampled swaps | $1.578$ | $3.167$ |

The leading one-swap examples are local short-span transports.  Empirically
their weighted scale approaches a bit less than $\log_2 3$ on these rows; that
is a candidate local scale, not yet a proved bound.

Randomly stacking swaps is also much less damaging than centered range suggests.
At row $(485,306)$:

| random swap depth | median weighted loss | max sampled weighted loss | median centered range |
|---:|---:|---:|---:|
| $2$ | $0.991$ | $2.861$ | $4.693$ |
| $4$ | $1.499$ | $4.027$ | $6.065$ |
| $8$ | $2.057$ | $4.623$ | $7.824$ |

Directed local search finds the expensive part of the space.  A local beam
search with swap span at most $8$ on row $(485,306)$ reached:

| beam depth | max weighted loss | leading shape |
|---:|---:|---|
| $4$ | $4.347$ | long local zero and one runs |
| $8$ | $5.608$ | an $0^8 1^{14}$-type defect block |
| $12$ | $5.796$ | an $0^9 1^{15}$-type defect block |

The same depth-$8$ clustered pattern grows with row scale:

| row | depth-$8$ local-beam max weighted loss |
|---|---:|
| $(65,41)$ | $3.258$ |
| $(149,94)$ | $4.323$ |
| $(233,147)$ | $4.851$ |
| $(485,306)$ | $5.608$ |

This is the first useful positive signal for Program A.  The weighted
functional does distinguish coherent delayed recovery from scattered mild
defects.  In particular, the row-$(485,306)$ local beam already exceeds the
rough $4.433$-bit loss scale relevant to the $10^{12}$ target.

### One giant drop saturates

The next construction sorts one cyclic AB segment into a zero block followed by
its one-block recovery.  That creates an explicit delayed-recovery defect while
preserving the row.  Its centered range keeps growing with segment length, but
its weighted loss plateaus:

| row | segment length | max weighted loss | max centered range |
|---|---:|---:|---:|
| $(485,306)$ | $12$ | $3.837$ | $5.676$ |
| $(485,306)$ | $24$ | $5.992$ | $10.356$ |
| $(485,306)$ | $48$ | $6.203$ | $19.131$ |
| $(485,306)$ | $96$ | $6.204$ | $36.676$ |
| $(485,306)$ | $192$ | $6.204$ | $72.356$ |
| $(4096,2584)$ | $24$ | $8.105$ | $10.358$ |
| $(4096,2584)$ | $48$ | $9.510$ | $19.134$ |
| $(4096,2584)$ | $96$ | $9.515$ | $36.686$ |
| $(4096,2584)$ | $192$ | $9.515$ | $72.376$ |

This is a sharp warning.  A single extremely long drop is not enough to make
weighted loss track centered range.  Once the best cyclic root can sit outside
the costly region, extending that region's internal excursion barely changes
the minimum reciprocal-prefix weight.

Even repeated copies do not add loss automatically.  Sorting evenly spaced
length-$48$ segments gave:

| row | sorted segment count | max weighted loss |
|---|---:|---:|
| $(485,306)$ | $1$ | $6.203$ |
| $(485,306)$ | $2$ | $5.646$ |
| $(485,306)$ | $4$ | $4.801$ |
| $(485,306)$ | $8$ | $3.755$ |
| $(4096,2584)$ | $1$ | $9.510$ |
| $(4096,2584)$ | $2$ | $8.394$ |
| $(4096,2584)$ | $4$ | $7.337$ |
| $(4096,2584)$ | $8$ | $6.309$ |

These repeated blocks add local recovery mass as well as descents, so they make
the worst root less bad.  Raw defect count, maximum run length, and centered
range are all insufficient summaries.

### Next metric

The next practical statistic should be rooted and weighted.  For every cyclic
root, record how long reciprocal-prefix mass remains suppressed before recovery
and then minimize that profile over roots.  The experiment to run after this
pilot is therefore:

1. extract rooted weighted prefix profiles for the AB word, the expensive
   clustered delayed-recovery words, and the cheap repeated-block words;
2. compress those profiles into a coverage or delayed-recovery statistic that
   predicts $W_{\min}$ better than centered range;
3. compare that statistic against high-floor positive near-return survivors in
   rows $(65,41)$, $(149,94)$, and $(233,147)$ before asking for a theorem.

The theorem-facing question has sharpened: can integer-cycle admissibility force
weighted delayed recovery at **every** root that could carry a high floor, not
merely some large descent somewhere in the cyclic word?

## Rooted Weighted-Recovery Target

The next Program A object should stay rooted and AB-anchored.  For a cyclic word
$b$ and a chosen root $r$, write

```math
P_{r,j}
  =
\frac{3^{\sum_{i<j} b_{r+i}}}{2^j},
```

and let a one at rooted step $j$ contribute

```math
c_r(j)
  =
\mathbf{1}_{b_{r+j}=1}P_{r,j+1}^{-1}.
```

Then

```math
C_r(h)=\sum_{0\le j<h} c_r(j),
\qquad
W_r=C_r(n),
\qquad
W_{\min}(b)=\min_r W_r.
```

The existing minimum-weight diagnostic is $W_{\min}$.  The new question is how
the minimum root reaches its weight relative to AB.  Let

```math
W_{\text{AB}}=W_{\min}(b_{\text{AB}})
```

in the same row.  The first recovery-time panel uses absolute AB mass levels

```math
T_r(q)
  =
\min\{h:C_r(h)\ge qW_{\text{AB}}\},
```

with `n + 1` meaning that the rooted profile never reaches the target in one
cycle.  The first implementation tracks $q=0.01$, $0.05$, and $0.10$.

The second panel compares prefix profiles directly.  At a documented AB floor
root, let $C_{\text{AB}}(h)$ be the AB cumulative mass.  For a candidate
minimum root define

```math
\delta_r(h)
  =
\frac{[C_{\text{AB}}(h)-C_r(h)]_+}{W_{\text{AB}}}.
```

The pilot stores both

```math
\max_h \delta_r(h)
```

and the normalized area

```math
\frac{1}{n}\sum_{h=1}^n \delta_r(h).
```

These quantities are implemented experimentally in
`tools/probe_weighted_recovery_profiles.py`, with reusable contribution and
all-root weight helpers in `collatz.bridge_analysis`.

Relative cumulative shares are still useful as shape diagnostics, but they are
not the primary recovery statistic.  A low-total root can appear to recover
quickly after normalizing by its own failed total.  AB-anchored mass thresholds
avoid that first trap.

### First AB-Anchored Comparison

The AB-anchored panel behaves as desired on the controlled counterexamples:

- on row $(485,306)$ a single sorted length-$48$ delayed-recovery block does
  not reach $5\%$ of $W_{\text{AB}}$ in one cycle and has AB-deficiency area
  about $0.4905$;
- four evenly spaced copies of that block remain bad but are milder: the
  AB-deficiency area falls to about $0.4760$ and the exact weighted loss falls
  from about $6.203$ bits to about $4.801$ bits;
- at rows $(65,41)$, $(149,94)$, and $(233,147)$ the single sorted
  length-$24$ block crosses from a delayed $10\%$ AB recovery threshold to
  failing even the $5\%$ threshold as row scale grows.

The same panel can reconstruct full survivor words from the retained AB-ranked
near-return report seeds.  For the first retained tables:

| retained survivor table | loss q50 | AB $T(0.10)$ q50 | deficiency area q50 |
|---|---:|---:|---:|
| row $(65,41)$ above-seed | $0.847$ | $7$ | $0.223$ |
| row $(149,94)$ above-seed | $1.997$ | $34$ | $0.361$ |
| row $(233,147)$ first above-seed shell | $2.810$ | $195$ | $0.426$ |
| row $(233,147)$ fixed $2^{30}$ floor side table | $2.051$ | $63$ | $0.366$ |

The row-$(233,147)$ above-seed replications include stronger individual
witnesses.  Several retained windows fail to reach $10\%$ of
$W_{\text{AB}}$ within the row, and a few fail the $5\%$ threshold too.
The fixed-floor row-$(233,147)$ side table is materially milder, so sampling
rule and candidate supply still matter before this becomes a row law.

### Current Reading

This is a better Program A target than centered range:

1. it uses the exact reciprocal-prefix terms behind the AB floor;
2. it distinguishes absolute failure to accumulate AB-scale mass from a
   profile that only looks fast after self-normalization;
3. it compares controlled defects with realized positive near-return survivors
   in the same language.

It is not yet a theorem-ready invariant.  Prefix-deficiency depth contains some
of the final floor loss by construction, and the current panel only profiles a
minimum-weight root.  The next stress tests should therefore ask:

- whether a small vector of AB-anchored recovery times predicts exact weighted
  loss on broader defect families without simply restating the objective;
- whether root-exposure versions of these metrics explain why rerooting makes
  repeated sorted blocks cheaper;
- whether the strongest high-floor integer near-return survivors remain
  unusually slow in AB-anchored recovery once larger row samples are available.

The first stress check supports the first item but narrows it.  On random
depth-$8$ AB swap defects, Pearson correlation with exact weighted loss was:

| row | AB $T(0.10)$ | centered range | deficiency depth | deficiency area |
|---|---:|---:|---:|---:|
| $(65,41)$ | $0.358$ | $0.703$ | $0.978$ | $0.894$ |
| $(149,94)$ | $0.642$ | $0.632$ | $0.970$ | $0.886$ |
| $(233,147)$ | $0.712$ | $0.607$ | $0.966$ | $0.888$ |
| $(485,306)$ | $0.755$ | $0.586$ | $0.966$ | $0.887$ |

Thus one AB-anchored recovery time becomes a better coarse discriminator than
centered range on the longer sampled rows.  Deficiency depth is much stronger
numerically but partly tautological: at full horizon it sees the final AB
weight deficit.  Deficiency area is more informative about duration, but it
still carries the final deficit.  The next nontrivial compression should keep
AB-anchored times or discounted early AB-mass profiles in view.

The first root-exposure check is also a caution.  In row $(485,306)$, measuring
which roots miss the AB $5\%$ and $10\%$ mass thresholds at the AB horizons
does not explain the repeated-block discount by itself:

| word | exact loss | all-root $5\%$ exposure | all-root $10\%$ exposure | floor-root exposure |
|---|---:|---:|---:|---:|
| AB | $0$ | $0$ | $0$ | $0$ |
| one sorted length-$48$ block | $6.203$ | $0.087$ | $0.074$ | $1$ |
| four sorted length-$48$ blocks | $4.801$ | $0.332$ | $0.283$ | $1$ |

Here "floor-root exposure" restricts to roots within a factor $2$ of the
minimum rooted weight.  Repeating the sorted blocks exposes more roots while
making the worst floor less bad.  Any root-coverage statistic therefore needs a
depth or mass scale, not only a count of slow roots.

### Survivor-class tractability check

The next probe asks the sharper Step-6 question directly.  The tool
`tools/probe_weighted_survivor_classes.py` filters fixed-row words by exact
weighted loss from the AB floor and optionally requires their minimum-weight
root to reach the AB $5\%$ and $10\%$ prefix-mass thresholds no later than AB.
It then reports two layers of structure:

1. outside the AB band: cyclic Hamming distance from AB, zero-defect mass,
   long-one-defect mass, and coarse run class;
2. inside the AB band: cyclic gap discrepancy for the $A$-gap necklace.

This is a tractability test, not a count for the long rows.  Exact rows enumerate
necklaces.  Larger rows compare ambient fixed-weight samples, random AB-band
necklaces, and AB-local swap samples as different importance probes.

The exact small-row staircase does not show durable collapse into the AB band.
At the tight $0.1$-bit weighted-loss budget:

| row | exact necklaces | survivors | retained classes |
|---|---:|---:|---|
| $(15,9)$ | $335$ | $1$ | AB only |
| $(18,11)$ | $1768$ | $7$ | $3$ AB, $3$ with `00`, $1$ long-one-run |
| $(20,12)$ | $6310$ | $3$ | $2$ AB, $1$ with `00` |
| $(22,13)$ | $22610$ | $11$ | $4$ AB, $7$ with `00` |

The first non-AB tight survivors are not exotic: they are nearby exchange
defects with small zero and long-one defect mass.  At these rows AB reaches the
chosen $5\%$ and $10\%$ mass levels within one or two rooted terms, so the
early-mass filter is effectively inert; these exact counts test weighted-floor
geometry more than the recovery-time compression.

The sampled larger rows separate the two structural failures.  Ambient
fixed-weight samples that pass a moderate weighted-loss filter remain far
outside AB.  More importantly, even after restricting the sample **to** the AB
band, low weighted loss does not force the upper mechanical AB arrangement:

| AB-band sample | tight budget | retained / $1200$ | retained AB distance | retained gap discrepancy |
|---|---:|---:|---|---|
| row $(65,41)$ | $0.1$ bits | $7$ | $4/6/8$ | $2/2/3$ |
| row $(149,94)$ | $0.25$ bits | $5$ | $26/30/42$ | $3/4/6$ |
| row $(233,147)$ | $0.5$ bits | $28$ | $58/72/88$ | $5/7/10$ |

Each range is minimum / median / maximum over the retained sampled necklaces.
The AB-timed $T(0.10)$ filter is nontrivial on the longer AB-band samples:
for the rows $(149,94)$ and $(233,147)$ rows above it keeps only $1$ and $2$
words respectively at those budgets.  But those retained words are still not
close to the distinguished AB word in cyclic Hamming distance or gap
discrepancy.  Shallow AB-swap samples reinforce the outside-band point: depth
$4$ supplies low-loss `00` survivors at all three longer rows.

The practical conclusion is negative but useful.  The first weighted-loss and
AB-anchored early-mass filters do **not** make the survivor class rapidly
collapse to a tiny AB/mechanical language at the rows now testable.  They still
help measure loss and delayed recovery.  For a cycle-bound route, the next
constraint must be sharper than this minimum-root floor-plus-early-mass panel,
or it must bring arithmetic into the filtering step before expecting a
tractable survivor family.

### Parking summary

This thread produced three useful outputs before parking the first AB-facing
survivor-collapse program:

1. Integer near returns organize first by Diophantine row supply and sign, not
   by immediate resemblance to the fixed-row AB extremizer.
2. The exact reciprocal-prefix functional matters: centered range and raw
   defect counts can badly misread rerooted weighted loss.
3. The first weighted-loss / early-mass survivor filters do not yield the small
   AB or mechanical class needed for a direct arithmetic exclusion step.

The tools and diagnostics remain available as comparison coordinates.  The
active question now broadens to the sequence-structure survey in
`sequence-structure-survey.md`: compare local-minimum blocks, row supply,
weighted profiles, residues, rational cycles, and generalized-map controls
before choosing another narrow proof target.
