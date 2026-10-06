# Hercher Local-Minimum Affine Program

## Purpose

This note records the next Hercher-facing direction after the latest
defect/absorption probes.  The working conclusion is that repeated statistics
on $D$, $\rho$, $\gcd(D,\rho)$, AB-nearness, and coarse defect buckets are not
meeting the integer-cycle problem.  They are useful negative controls, but they
keep rephrasing the relaxed cyclic quotient picture.

The next direction should ask a different question:

```text
Can many local-minimum block transitions be simultaneously ordered, positive,
integral, and compatible with one global scale?
```

This keeps the focus on why an integer m-cycle is constrained, rather than on
why a rational parity word has or lacks denominator absorption.

## Parked Channel

The following should be considered parked as a primary route:

- searching for better absorption in $D\mid\rho$;
- stratifying by AB-nearness, floor, or defect $L-m$ in the hope of a clean
  exclusion;
- probing $\rho$ residue statistics unless they are tied to a specific
  integer-local inequality;
- treating $Q_{\text{odd}}$ or $\mathbb{Z}/D\mathbb{Z}$ structure as more than
  coordinate infrastructure and negative control.

The reason is empirical and structural.  Recent probes repeatedly show that
absorption, floor, defect, and residual quality do not align into a theorem-like
survivor class.  The relaxed rational model is too permissive, and improving
the buckets has mostly improved the negative evidence.

## Main Target

Use local minima as the variables.  For a rise/fall block
$1^{k_i}0^{\ell_i}$, write the block transition as

```math
x_{i+1}
=
\frac{3^{k_i}x_i+c_i}{2^{k_i+\ell_i}}.
```

The cycle is then an $m$-variable affine system together with integer and order
constraints:

```math
x_i\in\mathbb{Z}_{>0},\qquad
x_i\text{ is a local minimum},\qquad
x_{i+m}=x_i.
```

The next question is whether the feasible integer region for these variables
becomes too thin, too ordered, or too scale-forcing when $m$ is large.

## Promising Angles

### 1. Local-Minimum Matrix And Inequality Cone

Build the explicit $m$-variable affine system from run pairs
$(k_i,\ell_i)$.  Then study the system together with inequalities, not only
with determinant or Smith form.

Useful objects:

- the local-minimum transition matrix;
- the affine offset vector;
- positivity and local-minimum inequalities;
- divisibility constraints for each block transition;
- determinant/SNF only as bookkeeping, not as the main statistic.

The key shift is from quotient invariants to an integer feasible region.

### 2. Product System With Additive Forcing

Each block has multiplicative ratio

```math
\lambda_i=\frac{3^{k_i}}{2^{k_i+\ell_i}}.
```

The local-minimum recurrence has the shape

```math
x_{i+1}=\lambda_i x_i+\epsilon_i.
```

A cycle needs the product of the $\lambda_i$ to close globally, but the additive
terms $\epsilon_i$ must remain coherent across many integer transitions.

Potential target:

```text
large m + near-neutral product + positivity
forces local minima above the verified search threshold.
```

This is closer to Hercher's size-forcing logic than another residue table.

### 3. Spacing Or Collision Of Local Minima

If a hypothetical cycle has many local minima below an upper bound $B$, then it
places many positive integers into a finite interval, each carrying a forward
block context.

Possible route:

```text
many local minima below B
+ many block contexts
=> two contexts are too close or collide
=> shorter cycle, forbidden merge, or scale contradiction.
```

This would be an integer-native pigeonhole or spacing argument.  It should be
tested on toy block systems before being aimed at large Hercher rows.

### 4. Reverse-Tree Compatibility Between Minima

A cycle with many local minima can also be viewed as many reverse-tree branches
glued into one closed component.  Rather than sampling forward parity words,
study whether prescribed rise/fall transitions can coexist in a closed
positive-integer reverse structure below a bound.

The useful question is:

```text
How many local minima with specified block transitions can coexist in one
closed reverse-tree component below B?
```

This may expose branch scarcity or local modular incompatibility that the
$Q_{\text{odd}}$ quotient erases.

### 5. Faithful Hercher Profiler Before More Novelty

Before making this too abstract, build a small profiler that reproduces the
shape of Hercher / Simons pressure:

- input a block profile $(k_i,\ell_i)$;
- compute the reciprocal or load terms that appear in the literature;
- compute the lower scale pressure on the minimum element;
- compare with the verified upper threshold;
- identify which block features drive the size explosion.

This is not an attempt to reprove Hercher immediately.  It is a way to learn
which integer-local constraints are actually doing work.

## Suggested First Step

Implement the local-minimum affine system explicitly for modest block profiles:

1. build the $m$ local-minimum variables and block transitions;
2. emit the affine matrix, offset vector, and per-block divisibility conditions;
3. attach positivity and local-minimum inequalities;
4. test the system on known trivial cycles and small artificial block profiles;
5. compare the feasible-region view with the existing cyclic quotient
   determinant/SNF view.

The success criterion is not better prediction of $\gcd(D,\rho)$.  The success
criterion is whether the local-minimum system exposes an integer size,
ordering, spacing, or feasibility constraint that is invisible in the relaxed
$Q_{\text{odd}}$ model.

## Current Hercher-$\rho$ Bridge Restart

The $Q_{\text{odd}}$ boundedness recurrence thread should now be treated as a
negative/clarifying result, not an active route.  After powers of $3$ are
removed from the denominator, the rational problem becomes a family of
fixed-offset integer numerator maps.  The useful residue is exact language for
parity cylinders, residuals, and block recurrences.

The next Hercher-facing experiment should therefore assume the local-ladder
theorem as a working conjecture and ask:

```text
Does fixed-row high-rho / local-ladder structure survive
Hercher-style integer admissibility constraints?
```

Concretely, compare these families in the same block-coordinate table:

- arbitrary exact or sampled fixed-row necklaces;
- high-$\rho_{\min}$ / high-floor neighborhoods predicted by the local-ladder
  conjecture;
- integer-realized near-return windows;
- Hercher-admissible or low-load block profiles.

For each word, record:

- local-minimum count $m$ and rise/fall pairs $(k_i,\ell_i)$;
- $\rho$, $\rho_{\min}$ when available, and block contribution shares;
- $D=2^n-3^u$, $\gcd(D,\rho)$, and residual $\rho-Dx$;
- reciprocal-load or Hercher pressure fields;
- parity-cylinder distance from the rational fixed point.

The first exact bridge table on row $(20,12)$ already suggests the right shape.
The highest-floor words occur at high local-minimum count, with balanced small
run lengths:

```text
m=7, floor=0.945, max runs 3/2, gcd(D,rho)=1;
m=8, floor=0.938, max runs 2/1, gcd(D,rho)=5.
```

Denominator absorption is inconsistent even inside this high-$\rho$ region.
The promising question is instead whether positive-integer m-cycle constraints
can actually sustain these balanced high-$m$ profiles at the scale required by
Hercher / Simons bounds.  If yes, the local-ladder conjecture may become a
useful numerator-side extremal input.  If no, the bridge may identify the
integer-native constraint that suppresses the symbolic $\rho$ tail.

The bridge table now records exact $\rho_{\min}/\rho_{\min,\text{AB}}$ ratios.
On the tested fixed rows this agrees numerically with the existing floor ratio,
so the table can be read directly as a high-$\rho_{\min}$ profile.  Small-row
exact scans show a consistent pattern:

- as the best fixed-row $\rho_{\min}$ ratio rises, local-minimum count $m$
  rises;
- max one/zero runs shrink toward balanced short runs;
- the largest block contribution share falls, so $\rho$ is spread across many
  blocks rather than dominated by one rise/fall block;
- reciprocal load rises with the high-$\rho_{\min}$ profile.

Sampled row $(65,41)$ shows the same symbolic direction: high sampled
$\rho_{\min}$ ratios around `0.74` occur near $m=15$--$17$, with max runs about
`4/3`--`5/4` and largest block contribution near `0.11`.

The integer-realized near-return windows point in the opposite direction.  In
the saved positive-window reports:

```text
row (65,41):  floor median about 0.550, m median 16;
row (149,94): floor median about 0.249, m median 35.5;
row (233,147): floor median about 0.143, m median 54;
row (317,200): floor about 0.060, m=75 in the saved witness.
```

The helper `tools/profile_hercher_rho_bridge.py` now puts the random fixed-row
sample, the sampled high-$\rho_{\min}$ frontier, and saved integer windows into
one cohort table.  Its first rows sharpen the signal:

```text
row (65,41):  integer-window median floor 0.550 vs top-sampled median 0.531;
row (149,94): integer-window median floor 0.249 vs top-sampled median 0.306;
row (233,147): integer-window median floor 0.143 vs top-sampled median 0.215;
row (317,200): integer-window floor 0.060 vs top-sampled median 0.147.
```

The row $(65,41)$ integer windows still overlap the high-$\rho_{\min}$ sampled
frontier, but by rows $(149,94)$, $(233,147)$, and $(317,200)$ the saved
integer near-return windows sit below that frontier while retaining similar
local-minimum counts.  Their residual density is also dramatically smaller,
as expected for actual positive near returns.  This is the first concrete
bridge signal: integer near-return admissibility may suppress the symbolic
high-$\rho$ tail even when $m$ is large and the block profile is balanced.
The next experiment should make this contrast systematic by comparing:

```text
fixed-row high-rho frontier
vs. random fixed-row baseline
vs. integer-realized near-return windows
```

inside the same Hercher block table.

One literature-facing check remains open: inspect the Hercher / Simons--de
Weger formulas for whether this $\rho_{\min}$ or rooted numerator structure is
already explicit, or whether it only appears implicitly through local-minimum
block offsets and reciprocal-load estimates.  The bridge should not claim
novelty until that comparison is done.

## Closing Hercher-Knight Structure Probe

The last high-cycle-adjacent experiment is now in
`tools/probe_knight_near_frontier.py`.  It asks whether saved integer
near-return windows carry a visible remnant of Knight's exact high-cycle
structure:

- distance from the upper Christoffel word;
- distance from reversal up to rotation;
- nearest-cylinder return bits before and after reversal;
- sampled fixed-row percentiles for each field.

The first coarse result was negative as a direct bridge to Hercher:

```text
integer near-return windows are extreme on return quality,
but not consistently close to the Christoffel frontier;
reverse-root diagnostics are mixed and do not expose a useful asymmetry.
```

After pushing the panel harder, a small conditional signal remains.  In
AB-targeted saved windows, higher floor tends to correlate with being closer to
the Christoffel/high-cycle word and relatively farther from reversal:

```text
row (65,41):  corr(floor, Christoffel distance) = -0.439,
              corr(floor, reverse-Christoffel raw gap) = 0.403;
row (149,94): corr(floor, Christoffel distance) = -0.191,
              corr(floor, reverse-Christoffel raw gap) = 0.330;
row (233,147): corr(floor, Christoffel distance) = -0.453,
              corr(floor, reverse-Christoffel raw gap) = 0.512.
```

The strongest individual windows have high same-row percentile contrast:

```text
row (65,41):  Christoffel pct 0.040, reverse pct 0.950;
row (317,200): Christoffel pct 0.090, reverse pct 0.980.
```

This should not be overstated.  A less targeted row $(149,94)$ scan weakens the
correlation, and exact fixed-row checks show that floor is generally
anti-correlated with Christoffel distance anyway.  The possibly interesting
extra feature is not Christoffel closeness alone, but:

```text
high-cycle nearness plus reversal-symmetry breaking.
```

This rounds out the current $\rho$ / Knight / Hercher probing.  The explored
channels now look like this:

- exact high-cycle frontier: known by Knight, not a novelty target;
- near-frontier distance: small conditional signal in AB-targeted windows, not
  yet robust under less targeted scans;
- denominator absorption $D\mid\rho$: largely orthogonal to $\rho$ height;
- actual integer cylinders: every word is realized, but the cylinder usually
  misses $\rho/D$ by too much to close or nearly close strongly;
- saved integer windows: visible block features explain much of their
  departure from the symbolic high-$\rho$ frontier.

The remaining avenue with real content is the local-minimum affine/integer
system described above.  It is the only branch in this cluster that has not
collapsed to a quotient-coordinate or high-cycle-frontier diagnostic.

## First Local-Minimum Affine System Probe

The helper `tools/probe_hercher_local_affine.py` now makes the block system
explicit.  For each local rise/fall block $1^k0^\ell$, it records

```math
2^{k+\ell}x_{i+1}-3^kx_i=c_{k,\ell},
```

plus the congruence class of $x_i$ modulo $2^{k+\ell}$ required for the block
transition to be integral.  This is the integer-local layer that the relaxed
$\rho/D$ quotient hides.

For the strongest row $(65,41)$ Knight-contrast saved window, the compact
block summary is:

```text
local minima m=16;
max runs 5/3;
expansion blocks 8/16;
slope min/median/max 0.375/1.037/3.797;
residue fraction min/median/max 0.117/0.375/0.719.
```

The first transition in that window is already illustrative:

```text
1^5 0^1:
64 x_1 - 243 x_0 = 211,
x_0 = 31 mod 64.
```

The row $(233,147)$ high-contrast window is more severe:

```text
1^9 0^1:
1024 x_1 - 19683 x_0 = 19171,
x_0 = 511 mod 1024.
```

This suggests a concrete next Hercher-facing question:

```text
Can many prescribed local-minimum congruence classes, with alternating
expansion/contraction slopes, coexist with positivity, ordering, and a global
scale below Hercher/verified thresholds?
```

That is a stronger integer-native target than another global $\gcd(D,\rho)$
probe.  It also connects back to the weak Knight signal: high-cycle-near,
reversal-breaking, distributed-$\rho$ windows appear as balanced systems with
many moderate local congruence constraints rather than a single dominant block.

## Literature Check And First Admissibility Probe

The first literature pass says this direction is adjacent to known work, but
not simply a duplicate of the Hercher / Simons--de Weger machinery.

- Hercher's 2023 paper, [There are no Collatz m-Cycles with $m\le 91$](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html),
  is explicitly a positive-integer local-minimum argument: it improves the
  Simons--de Weger local-minimum lower bound to $m\ge92$ and relates future
  odd-count bounds to verified convergence ranges.  Its active variables are
  $n_i$, $k_i$, $\ell_i$, reciprocal sums $T(n_i)$, and bounds on
  $(K+L)/K$.
- Simons--de Weger, [Theoretical and computational bounds for m-cycles of the
  3n+1-problem](https://research.rug.nl/en/publications/theoretical-and-computational-bounds-for-m-cycles-of-the-3n1-prob/),
  is likewise an m-cycle/local-minimum bound in the positive-integer class.
- The recent paper [Collatz high cycles do not exist](https://www.sciencedirect.com/science/article/pii/S0012365X25004200)
  is much closer to the fixed-row rational numerator geometry.  It explicitly
  studies rational cycles by parity vectors, identifies the high-cycle vector
  with an upper Christoffel word, and proves those rational high cycles are not
  integer cycles.

So the novelty question should be stated narrowly.  The balanced/high-cycle
Christoffel layer is not new.  The possible project-local contribution is the
intermediate diagnostic:

```text
rank actual integer near-return windows against sampled fixed-row
rho-min / floor frontiers and Hercher block coordinates.
```

The helper `tools/probe_hercher_rho_admissibility.py` now does this.  It
compares saved integer windows with a sampled fixed-row baseline and reports
the empirical percentile of the window's $\rho_{\min}$ / AB-floor ratio.

First run, using `1000` fixed-row samples per row:

```text
row (65,41):  floor pct median 0.990, m pct 0.734, term-share pct 0.025;
row (149,94): floor pct median 0.907, m pct 0.647, term-share pct 0.085;
row (233,147): floor pct median 0.770, m pct 0.507, term-share pct 0.267;
row (317,200): floor pct 0.275, m pct 0.652, term-share pct 0.718.
```

This is more nuanced than a simple suppression story.  The smaller saved rows
are genuinely high-$\rho_{\min}$ among random fixed-row words, while the row
$(317,200)$ saved witness is not.  Local-minimum count is not the suppressing
coordinate by itself: row $(317,200)$ has a middling-to-high $m$ percentile but
a low floor percentile.  The block-term signal is especially suggestive:
high-floor integer windows in the smaller rows have unusually distributed
$\rho$ mass across blocks, while the row $(317,200)$ witness has a much more
concentrated largest block term.  The visible integer-admissibility cost is
therefore not "many minima" but something sharper in the block language, such
as long rise runs, residual realization, or block-term placement.

A follow-up run conditioned on comparable $m$ (`--m-radius 2`) says this is not
just an $m$ artifact:

```text
row (65,41):  conditional floor pct median 0.994, term-share pct 0.024;
row (149,94): conditional floor pct median 0.904, term-share pct 0.098;
row (233,147): conditional floor pct median 0.718, term-share pct 0.268;
row (317,200): conditional floor pct 0.268, term-share pct 0.723.
```

The row $(317,200)$ witness also has conditional max-one-run percentile about
`0.987`, so the first concrete structure signal is:

```text
large-row integer near-return windows may depart from the high-rho frontier
through unusually long rise runs and concentrated block numerator mass,
even at ordinary-to-high local-minimum count.
```

A sharper peer-conditioned run used `3000` fixed-row samples and compared each
integer window to sampled words with comparable $m$, max one-run, max zero-run,
and largest block-term share.  The medians were:

```text
row (65,41):  peer floor pct 0.944;
row (149,94): peer floor pct 0.801;
row (233,147): peer floor pct 0.616;
row (317,200): peer floor pct 0.583.
```

This weakens the idea of an additional hidden floor penalty once the visible
block profile is matched.  The row $(317,200)$ window is low relative to all
fixed-row words, but ordinary relative to its narrow block-profile peers.  The
current best reading is therefore:

```text
integer near-return admissibility may select block profiles with long rise
runs and concentrated rho mass; the low floor may then be a consequence of
that visible profile, not a separate unexplained suppression.
```

This also clarifies how Knight's high-cycle result should be used here.  It is
worth studying in detail as the clean fixed-row extremal boundary condition:
upper Christoffel words are the rational high-cycle / high-$\rho$ frontier, and
Knight proves that exact frontier is integer-hostile.  The applicable question
for this project is whether nearby integer windows peel away from that frontier
by a describable block mechanism: long rise runs, concentrated $\rho$ terms,
residual placement inside parity cylinders, or some combination.

Next target:

```text
test whether the long-rise / concentrated-term block profiles are genuinely
enriched among integer near-return windows, or merely artifacts of the saved
window search procedure.
```

If they are enriched under neutral search protocols, the bridge has a concrete
integer-admissibility signal.  If not, this direction is probably a useful
negative control rather than a proof route.

A first broader check used positive-row and less AB-targeted saved reports:

```text
scan row (149,94): floor pct median 0.652, peer floor pct 0.557,
                   term-share pct median 0.402;
scan row (233,147): floor pct median 0.720, peer floor pct 0.584,
                   term-share pct median 0.292;
scan row (317,200): same saved witness as above.
```

This weakens a too-strong enrichment claim.  Under less targeted positive-row
searches, integer near-return windows are not always near the high-$\rho$
frontier and are not always extremely term-distributed or term-concentrated.
The reliable signal so far is conditional rather than absolute: once a window
has a long-rise / concentrated-term profile, its floor is ordinary among
similar fixed-row peers.

## Local-Affine Pressure And Diffusion

The next probe moved the diffusion question fully into local-minimum affine
coordinates.  For each block profile $(k_i,\ell_i)$, the tool
`tools/probe_hercher_affine_pressure.py` builds the actual local system

```math
x_{i+1}
=
\frac{3^{k_i}x_i+c_i}{2^{k_i+\ell_i}},
```

then scores the rational local-minimum profile by Hercher-facing quantities:

- local-minimum reciprocal load
  $\min_i x_i\cdot m^{-1}\sum_i 1/x_i$;
- local profile spread $\max_i x_i/\min_i x_i$;
- number of expansion blocks $3^{k_i}>2^{k_i+\ell_i}$;
- largest local congruence modulus $2^{k_i+\ell_i}$;
- additive pressure
  $\sum_i c_i/2^{k_i+\ell_i}$ normalized by $\min_i x_i$;
- effective spread of the composed additive block terms, recorded as inverse
  Simpson $E/m$ and largest term share.

This should be read as a Hercher-space diagnostic, not as another
$D\mid\rho$ or $\rho/D$ test.  The additive terms are the offsets in the
local-minimum recurrence.  They are related to the composed cyclic numerator,
but the question being asked is local:

```text
does additive forcing spread make the m-variable local-minimum profile more
or less useful for Hercher-style size / reciprocal-load pressure?
```

The first sampled rows give a consistent answer.  Diffuse additive forcing
regularizes the local-minimum profile:

```text
row (40,25), high-m diffuse:
  median local load       0.545
  median x spread         5.265
  median additive pressure 0.635

row (40,25), high-m concentrated:
  median local load       0.235
  median x spread         24.563
  median additive pressure 2.226
```

```text
row (65,41), high-m diffuse:
  median local load       0.399
  median x spread         13.070
  median additive pressure 0.042

row (65,41), high-m concentrated:
  median local load       0.167
  median x spread         78.405
  median additive pressure 0.131
```

```text
row (80,50), high-m diffuse:
  median local load       0.342
  median x spread         23.493
  median additive pressure 2.448

row (80,50), high-m concentrated:
  median local load       0.144
  median x spread         166.569
  median additive pressure 7.690
```

This is not the hoped-for direct Hercher leverage.  If the intended lower-bound
argument needs large additive pressure or a spiky local profile to force scale,
then diffusion weakens that naive pressure.  Diffusion makes the profile
flatter, raises reciprocal-load regularity, and removes the extreme local
spikes.  In that sense the first result is a partial negative for using
diffusion as an additive reducer.

The likely reason is the same mechanism seen in the shifted-$\rho$ Haar /
exponential-random-walk picture.  Concentrated block terms are rare-path,
large-deviation events: a few long rise-heavy or badly placed blocks carry a
large share of the additive mass.  Those events produce low effective
diffusion, huge local profile spread, and high additive pressure.  Diffuse
profiles are closer to the typical balanced region of the word process, where
many moderate blocks share the forcing and the local minima stay more even.

So the structural information was probably being aimed at the wrong inequality.
The useful implication is not

```text
diffusion => stronger additive pressure.
```

The data instead says

```text
diffusion => regular local-minimum profile,
concentration => spiky profile with larger additive pressure.
```

The next theorem target must therefore choose which side Hercher actually uses.

- If Hercher/Simons pressure comes from reciprocal sums, ordering, and many
  comparable local minima, then diffusion may still help: it creates a stable
  averaging regime where local estimates are less vulnerable to one exceptional
  block.
- If the available lower bound comes from large local additive forcing or
  profile spikes, then diffusion is the wrong lever and the concentrated
  profiles are the relevant obstruction class.

The right follow-up is to reconnect this local-affine table with the original
word discovery in the Haar cascade:

```text
Haar / exponential random walk
  => identifies typical diffuse words and rare concentrated branches;

local-minimum affine pressure
  => tests which branch type strengthens Hercher-native inequalities;

integer admissibility
  => asks whether the branch type selected by Hercher pressure can also satisfy
     local congruences, positivity, ordering, and global closure.
```

Until that last inequality is identified, the result should be treated as a
clarifying negative control rather than proof progress: diffusion is real
structure, but it does not automatically become Hercher admissibility pressure.

## Integer Supply Caution And Tree Pivot

The obvious next experiment is to ask whether actual integer trajectories
supply diffuse or concentrated word profiles.  The helper
`tools/probe_integer_diffusion_supply.py` ranks saved integer near-return
windows against sampled fixed-row word baselines and against narrower peers
with comparable $m$ and max run lengths.

This must be interpreted cautiously.  A near-return window is not a hypothetical
cycle.  It is only evidence about which finite parity words are supplied by
ordinary positive integer trajectories under a particular search protocol.  It
cannot prove that a true integer cycle, assumed not to exist, would be diffuse
or concentrated.

The first AB-targeted reports show a strong diffuse bias in smaller rows:

```text
row (65,41), AB-targeted saved windows:
  median E/m percentile        0.968
  median top-share percentile  0.037
  median peer E/m percentile   0.966
  median peer top percentile   0.049
```

```text
row (149,94), AB-targeted saved windows:
  median E/m percentile        0.933
  median top-share percentile  0.048
  median peer E/m percentile   0.946
  median peer top percentile   0.055
```

But the signal weakens and becomes search-dependent:

```text
row (233,147), AB-targeted saved windows:
  median E/m percentile        0.710
  median top-share percentile  0.300
  lowest supplied E/m          0.038
```

```text
row (149,94), less AB-targeted positive-row scan:
  median E/m percentile        0.700
  median top-share percentile  0.345
  lowest supplied E/m          0.082
```

So the current supply read is mixed:

```text
AB-targeted near-return searches can strongly select diffuse words,
but ordinary positive-row scans can supply very concentrated words too.
```

This is exactly why near-cycle experiments are not enough.  They measure
finite-window supply, not cycle admissibility.  The more appropriate next
object is a reverse-tree / prefix-admissibility experiment:

```text
target row or block profile
  -> enumerate or beam-search positive reverse-tree prefixes
  -> score prefix word diffusion and local-affine pressure
  -> compare survival/supply of diffuse vs concentrated prefixes
```

The repo already has the right starting surface:

- `tools/backward_tree_row_supply.py` for constrained reverse-tree beam search;
- `tools/beam_search_row_supply.py` for forward seed supply to target rows;
- `tools/decompose_integer_row_supply.py` for separating row supply from word
  quality;
- `tools/exact_reverse_tree_scale_panel.py` for exact small reverse-tree scale
  panels;
- legacy notebooks `notebooks/coll_extension.ipynb` and
  `notebooks/nb trees/*` for older reverse-tree and tree-construction
  experiments.

This is a better way to reconnect word diffusion to integer structure.  It
does not ask whether a non-existent cycle is observed.  It asks whether the
integer tree preferentially supplies, suppresses, or neutrally carries diffuse
prefixes under row and positivity constraints.  If diffusion is useful for a
Hercher-style argument, it should appear as a prefix-supply or prefix-scarcity
phenomenon before exact cycle closure is imposed.

## Reverse-Tree Diffusion Supply Result

The exact prefix version of that experiment now exists in
`tools/probe_reverse_tree_diffusion_supply.py`.  It enumerates positive
reverse-tree prefixes from one or more terminal values, scores the forward word
by the same local-affine diffusion fields, and ranks the supplied prefixes
against same-row fixed-word baselines.  It also ranks against peers with
similar $m$ and max run lengths.

The result is a useful negative control:

```text
positive reverse-tree prefix admissibility does not force diffusion.
```

For terminal `17`, depth up to `18`, floor `5`, the lowest-diffusion supplied
prefixes were extreme even relative to same-row word baselines:

```text
row (17,5): E/m 0.221, top share 0.950,
            E/m percentile 0.006, peer E/m percentile 0.014;

row (18,6): E/m 0.231, top share 0.928,
            E/m percentile 0.037, peer E/m percentile 0.043;

row (17,6): E/m 0.237, top share 0.917,
            E/m percentile 0.010, peer E/m percentile 0.015.
```

The terminal `1` control gives the same qualitative behavior.  Low-diffusion
prefixes are naturally supplied by the positive reverse tree, usually through
long zero-run / sparse-odd structure.  This separates the phenomena:

```text
AB-targeted near-return windows can be diffuse,
but the positive integer tree itself carries concentrated prefixes.
```

Therefore diffusion, high or low, should not be described as a direct
conditioner of cycle limits.  It is a real word statistic and sometimes a
search-protocol statistic, but it is not by itself an integer-prefix
admissibility obstruction.  Any Hercher use would need extra hypotheses, such
as bounded run lengths, high local-minimum count, reciprocal-load constraints,
scale-drift windows, or modular compatibility.

## Integer-Supply Cross-Domain Program

The integer-supply, adversarial AB-floor, tailored reverse-tree, and
cross-domain survey work has moved to
`docs/research/integer-supply-cross-domain-program.md`.  That thread is related
to the Hercher local-minimum affine program, but it now uses integer trajectory
supply as the outer filter and compares supplied words across several domains:

- AB floor / reciprocal-prefix mass;
- Hercher local-minimum affine quantities;
- $\rho$ / Haar / dyadic cascade quantities;
- endpoint return quality and reverse-tree supply;
- modular color context.

The Hercher-facing takeaway is currently:

```text
integer-supplied near-critical words have suppressed AB floor and poor
reciprocal-prefix mass placement, but this is an experimental supply fact,
not yet a theorem about hypothetical cycles.
```

The most recent cross-domain survey on row $(317,200)$ found that supplied
terminals are not high-floor outliers even relative to a crude random fixed-row
baseline:

```text
AB floor top:
  AB       1.000
  random   0.345
  supplied 0.173

weighted loss top:
  AB       0.000
  random   4.980
  supplied 4.706

AB deficit area top:
  AB       0.000
  random   0.481
  supplied 0.482
```

This keeps integer supply attractive as a search filter, but the current data
does not yet supply a clean Hercher-style proof lever.  The next search
direction belongs in the cross-domain note: build more diverse forward terminal
supply and search anchored local neighborhoods around supplied words.

## Colored / Modular Tree Direction

The older colored-tree work is relevant to that last point.  The modules
`collatz.colorint` and `collatz.ctree` define a reverse-tree view where integer
nodes are colored by small modular residue classes:

- odd values use residue classes modulo `6`;
- even values use residue classes modulo `9`;
- `Ctree` nodes expose `.color`, `.iscolor(...)`, and filter/highlight hooks;
- `Filter.color(...)` can build modular-color subtrees.

The associated notebooks are `notebooks/coll_extension.ipynb` and
`notebooks/nb trees/*`, plus the AB graph/tree notebooks.  This material has
not yet been folded into the new reverse-state probes, but it points to a more
promising class of Hercher-facing tests:

```text
reverse-tree prefix supply
  + modular color / residue transitions
  + row and local-minimum block statistics
  => search for integer-native conditioners of Hercher bounds.
```

This is likely more relevant than diffusion alone.  Diffusion measures how
word mass is spread; color/modular structure measures which integer residue
classes the tree actually supplies and how branches can continue.  A useful
next probe would take the exact reverse states from
`tools/probe_reverse_tree_diffusion_supply.py`, attach `ColInt.color` sequences
and transition counts, then ask whether color patterns correlate with:

- survival under floor / scale-drift constraints;
- high or low diffusion;
- local reciprocal-load pressure;
- long-run concentration;
- target-row supply.

If a Hercher-style bound can be improved computationally, this modular tree
layer is a better candidate for the missing integer-native structure than
diffusion by itself.
