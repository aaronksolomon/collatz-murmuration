# Integer Tree Cylinder Program

This note records the current research direction around integer trajectory
supply, Haar-rooted local cylinders, and possible cycle-bound leverage.  It is
a companion to `trajectory-structure-supply.md`, but it should be read as a
more focused program: the broad row / $m$ / floor / return surveys have exposed
a possible tree mechanism, and this file tracks that mechanism.

**Working-note convention:** append new results as dated or titled sections.
This is a research log, not a polished paper draft.  Keep negative tests,
failed models, and small falsification probes; they are useful for separating
real structure from visual or sampling artifacts.

## Core Question

Can actual integer trajectory windows be shown to avoid, or at least sparsely
supply, the symbolic high-floor word classes that would be dangerous for a
Hercher-adjacent cycle bound?

The current evidence suggests that the right object is not a global modular
class, not $m$ alone, and not endpoint return alone.  The promising object is a
short two-sided cylinder around the Haar minimum of the cyclic word:

```text
incoming block before Haar root  +  outgoing prefix after Haar root.
```

Equivalently, for a supplied word $b$, rotate to a canonical root
$r(b)$ at a Haar/local weighted minimum and study

```text
(b_{r-H},...,b_{r-1}) -> (b_r,...,b_{r+K-1}).
```

The observed integer-supplied words concentrate in some of these rooted
two-sided cylinders much more strongly than random fixed-row symbolic words.
That concentration appears especially strong after conditioning on low Haar
weighted loss, which is the same tail that drives high AB floor.

## Why This Became A Separate Thread

The previous Hercher-facing diffusion attempt asked whether block diffusion
itself could improve Hercher-style local-minimum bounds.  The naive translation
was too direct: diffusion weakened rather than strengthened the available
Hercher inequalities, or else lived in a rational numerator space without a
clear integer-cycle admissibility mechanism.

The integer-supply surveys changed the emphasis.  Instead of asking whether a
generic word statistic improves Hercher bounds, this thread asks whether
integer trajectory supply itself is structured by the preimage tree in a way
that suppresses symbolic danger classes.

The distinction is important:

```text
old attempt:
  arbitrary symbolic word -> diffusion statistic -> Hercher inequality

current attempt:
  integer trajectory tree -> rooted cylinder supply -> low-loss/high-floor tail
  -> possible cycle-bound input
```

This is still Hercher-adjacent because the eventual goal is to reduce the
symbolic candidate space for integer cycles.  But the active mechanism is an
integer-tree supply theorem, not a direct Hercher affine inequality.

## Broad Survey Results

The large completed probes support a layered model.

### Row Supply

The broad `mtail_*` classification fit is:

```text
log(match/seed) = 2.999 - 0.03530 n,
half-life about 19.6 rows.
```

For the near-critical rows in these experiments, $u/n \approx 0.63$, and the
Bernoulli row large-deviation rate is about $0.034$ per row.  The observed
slope is therefore well explained by the exact row event itself:

```text
integer window survives to length n
  and has exact row (n,u).
```

This does not yet prove independence or mixing, but it is a strong warning
against overfitting the first-order supply drop to modular color or endpoint
return.

### Local-Minimum Count

Conditional on row, observed $m$-band supply mostly tracks the random fixed-row
cyclic run-count law.  Representative rows:

| row | highest nonempty $m$ band | observed share | random fixed-row share |
|---:|---:|---:|---:|
| $(149,94)$ | $40$-$49$ | $0.053$ | $0.052$ |
| $(233,147)$ | $60$-$69$ | $0.077$ | $0.078$ |
| $(317,200)$ | $80$-$99$ | $0.083$ | $0.093$ |
| $(340,214)$ | $80$-$89$ | $0.494$ | $0.495$ |
| $(360,227)$ | $90$-$99$ | $0.117$ | $0.110$ |

The current interpretation is:

```text
integer supply does not obviously force AB-like m;
supplied m is usually random-fixed-row typical or moderately elevated.
```

This matters because AB-level alternation is a much deeper symbolic tail than
the moderately high $m$ bands we can still find in integer windows.

### Floor And Haar Loss

The symbolic placement probes show that high AB floor is primarily a
low-Haar-loss event, not a high-$m$ event.

For $(317,200)$ in 100,000 fixed-row symbolic samples:

| cohort | count | floor top | $m$ top | $m/m_{\text{AB}}$ top | loss top |
|---|---:|---:|---:|---:|---:|
| all | 100000 | $0.342$ | $92$ | $0.786$ | $5.574$ |
| floor $\ge 0.25$ | 49 | $0.342$ | $86$ | $0.735$ | $2.000$ |
| loss $\le 2$ | 49 | $0.342$ | $86$ | $0.735$ | $2.000$ |

For $(401,252)$ in 75,000 fixed-row symbolic samples:

| cohort | count | floor top | $m$ top | $m/m_{\text{AB}}$ top | loss top |
|---|---:|---:|---:|---:|---:|
| all | 75000 | $0.260$ | $114$ | $0.765$ | $6.691$ |
| floor $\ge 0.25$ | 2 | $0.260$ | $97$ | $0.651$ | $1.970$ |

So high floor can occur without AB-level $m$.  The sharp symbolic object is
better described by low weighted loss, deficit area, and early mass placement.

### Endpoint Return

Integer tail-coupling probes show weak correlation between placement and return.

For $(317,200)$ over 1,000,000 starts:

```text
eligible: 577834
matched windows: 176
corr(floor,Q): -0.016
corr(loss,Q): -0.052
```

For $(360,227)$ over 1,000,000 starts:

```text
eligible: 470028
matched windows: 31
corr(floor,Q): -0.043
corr(loss,Q): -0.005
```

Dropping return entirely made the first structural layers clearer.  On rows
$(317,184)$ and $(317,190)$, high floor still selected low Haar loss with only
moderate $m$.

The current read is:

```text
return is a later endpoint tail;
the first tree-supply theorem should ignore return.
```

## Failed Simple Model: One-Sided Prefix Continuation

The first prefix-cylinder observation was encouraging: integer-supplied words,
rooted at the Haar minimum, were strongly concentrated in certain outgoing
prefixes.  For example, on $(317,184)$:

| prefix | cohort | integer share | symbolic share | lift |
|---|---|---:|---:|---:|
| `1101101011` | floor $\ge 0.15$ | $0.66667$ | $0.00448$ | $148.7$ |
| `1101101011` | loss $\le 3$ | $0.41860$ | $0.00412$ | $101.5$ |
| `1011111101` | floor $\ge 0.1$ | $0.20000$ | $0.00667$ | $30.0$ |

But the direct continuation model failed.  Forcing the lifted prefix cylinder
and sampling starts of the form $x=r+2^k t$ did not produce unusually rich
forward suffix continuation compared with random same-$(k,v)$ prefixes.

This falsified the naive hypothesis:

```text
lifted outgoing prefix alone has unusually high forward continuation supply.
```

The failure is informative.  A Haar-rooted prefix is not simply the start of a
forward window.  It carries predecessor/root-placement information from the
integer tree.

## Current Positive Model: Two-Sided Rooted Cylinders

The adjusted hypothesis is:

```text
integer-supplied low-loss words concentrate in short two-sided cylinders around
the Haar root, more strongly than either incoming or outgoing side alone.
```

A two-sided cylinder records an incoming block before the root and an outgoing
prefix after the root.  The useful lift is:

```math
\frac{
P_{\text{integer}}(\text{incoming}=a,\text{outgoing}=c \mid \text{row},\text{cohort})
}{
P_{\text{symbolic}}(\text{incoming}=a,\text{outgoing}=c \mid \text{row},\text{cohort})
}.
```

Here the symbolic denominator is a random fixed-row baseline, rooted the same
way and conditioned on the same cohort.

### H6 Results

The latest H6 probes give a strong signal.

For $(317,184)$:

```text
integer seen: 30000
integer eligible: 9434
integer records: 3098
symbolic records: 120000
```

Top examples:

| cohort | joint cylinder | integer share | symbolic share | lift |
|---|---|---:|---:|---:|
| loss $\le 3.5$ | `in=001000 -> out=1110011000` | $0.07035$ | $0.00007$ | $1058.7$ |
| all | `in=110000 -> out=1111000001` | $0.00936$ | $0.00002$ | $561.7$ |
| loss $\le 3$ | `in=010000 -> out=1101011111` | $0.15323$ | $0.00029$ | $529.2$ |
| floor $\ge 0.15$ | `in=011000 -> out=1111010101` | $0.54545$ | $0.00179$ | $305.5$ |

For $(317,190)$:

```text
integer seen: 50000
integer eligible: 15748
integer records: 669
symbolic records: 120000
```

Top examples:

| cohort | joint cylinder | integer share | symbolic share | lift |
|---|---|---:|---:|---:|
| loss $\le 3$ | `in=100000 -> out=1100101010` | $0.29032$ | $0.00014$ | $2016.6$ |
| all | `in=101000 -> out=1011100001` | $0.02392$ | $0.00002$ | $1435.0$ |
| floor $\ge 0.1$ | `in=100000 -> out=1100101010` | $0.16438$ | $0.00013$ | $1272.2$ |
| loss $\le 3$ | `in=011000 -> out=1111000101` | $0.35484$ | $0.00029$ | $1232.4$ |

The exact top cylinders move with row and sample, but the phenomenon is stable:
joint incoming/outgoing cylinders have far stronger lift than outgoing prefix
alone.

## Working Interpretation

The integer preimage tree appears to impose local rooted constraints that are
not visible in uniform fixed-row symbolic sampling.  These constraints do not
show up as a simple global $m$ restriction.  They appear after:

1. taking actual integer trajectory windows,
2. rotating the word to a Haar/local weighted minimum,
3. looking at short incoming and outgoing blocks together,
4. conditioning on low Haar loss or high AB floor.

This suggests a possible route to a structural theorem:

```text
integer tree supply for near-critical rows is not equidistributed over
Haar-rooted two-sided symbolic cylinders.
```

That statement alone is not enough for a cycle bound.  The cycle-bound value
would come from showing that the cylinders favored by integer supply are
incompatible with, or strongly limit, the low-loss/high-floor tail needed for
dangerous cycle words.

## Candidate Lemmas

The following are deliberately staged from easier to harder.

### Lemma A: Row Supply Is First-Order Bernoulli

For near-critical rows,

```text
P(integer window has row (n,u))
```

should be controlled at the large-deviation scale by the parity row cost
$D(u/n\,\|\,1/2)$, with only subexponential or mild correction from survival.

This is the broadest and cleanest empirical regularity, but by itself it does
not rule out cycles.

### Lemma B: Conditional $m$ Is Fixed-Row-Like

Given row $(n,u)$, supplied local-minimum counts should remain close to the
cyclic run-count baseline at the exponential scale.

This would rule out a naive hidden supply of AB-like alternation.

### Lemma C: High Floor Is Low Haar Loss

At fixed row, high AB floor should be converted to a low-Haar-loss condition,
possibly with deficit-area and early-share refinements.

This is likely a symbolic lemma, independent of integer supply.

### Lemma D: Integer Supply Has Rooted Cylinder Concentration

For actual integer-supplied words rooted at the Haar minimum, the two-sided
cylinder law differs strongly from the symbolic fixed-row law.  The empirical
version is lift; the theorem version should be a structural description of the
preimage-tree residues producing the lift.

This is the first genuinely new-looking tree component.

### Lemma E: Favored Integer Cylinders Do Not Support Enough Low Loss

This is the hard target.  One possible form:

```text
inside the rooted cylinders heavily supplied by the integer tree,
the low-Haar-loss/high-floor tail is exponentially smaller than in the
unconditioned symbolic row.
```

Or a weaker usable form:

```text
the union of integer-favored rooted cylinders misses the extremal low-loss
frontier at a positive exponential rate.
```

If something like this is true, it could become a real cycle-bound lever.

## What A Proof Path Might Need

The most plausible proof path is not purely statistical.  A statistical fit
can motivate the statement, but the final mechanism probably needs an
algebraic tree model.

A proof-oriented route would include:

1. **Exact cylinder algebra.**  For a short incoming/outgoing block around a
   root, write the affine map that connects the root value, predecessor depth,
   endpoint value, row remainder, and parity suffix.
2. **Residue-class supply.**  Characterize which two-sided cylinders have many
   admissible integer roots modulo $2^H$ and small odd moduli induced by the
   block.
3. **Root-placement compatibility.**  Add the condition that the chosen root is
   the Haar/local weighted minimum, not merely an arbitrary point in the word.
4. **Low-loss compatibility.**  Express Haar weighted loss after fixing a
   two-sided cylinder.  Determine whether favored integer cylinders force an
   unfavorable initial mass profile or deficit.
5. **Exponential extension bound.**  Bound the number of suffix completions
   from a favored cylinder that can keep loss below a threshold.

The hard step is 5.  But steps 1--4 are concrete and can be probed now.  They
should tell us whether the two-sided lift is an algebraic supply fact or a
sampling artifact.

## Proposed Study Plan

### Phase 1: Stabilize The Phenomenon

- Repeat H4/H6/H8 two-sided lift probes on several rows: $(317,184)$,
  $(317,190)$, $(317,200)$, $(360,227)$, and a lower row such as $(233,147)$.
- Record not only top lifts but also cumulative mass: top 5, top 10, top 20
  joint cylinders under each cohort.
- Compare incoming-only, outgoing-only, and joint lifts in the same table.
- Track whether the same incoming blocks recur across rows: `001000`,
  `011000`, `100000`, `101000`, `110000`, etc.

### Phase 2: Algebraic Classification

- For each high-lift cylinder, compute:
  - incoming block value and ones count;
  - outgoing prefix value and ones count;
  - root affine map;
  - root residue modulo $2^H$;
  - endpoint multiplier and offset over the short block;
  - Haar-root local height change across the two-sided block.
- Group cylinders by affine invariants, not just bit strings.
- Ask whether high-lift cylinders are exactly, or approximately, the cylinders
  with unusually large root-residue supply.

### Phase 3: Low-Loss Extension Model

- Fix a high-lift cylinder and sample symbolic completions at the same row.
- Measure the conditional low-loss tail relative to the unconditioned fixed-row
  baseline.
- Do the same for low-lift or random cylinders with matched local ones count.
- If favored integer cylinders have worse low-loss extension tails, this is the
  first direct bound mechanism.

### Phase 4: Tree-Supply Bound Attempt

- Build a finite-state or transfer-matrix model for rooted two-sided cylinders.
- Separate row cost, cylinder supply cost, and low-loss extension cost.
- Try to prove an exponential upper bound of the form:

```math
P_{\text{integer}}(\text{row }(n,u), \text{loss}\le L)
  \le
  \exp(-c_{\text{row}}n - c_{\text{loss}}n + o(n)).
```

Even a small positive $c_{\text{loss}}$ after row conditioning would be a
meaningful improvement over the broad row-only picture.

### Phase 5: Reconnect To Cycle Bounds

- Translate low-loss/high-floor suppression into the existing AB floor and
  Hercher-adjacent cycle-bound language.
- Keep return/closure separate until the floor mechanism is understood.
- Only after a tree/floor theorem exists, ask whether endpoint return supplies
  an additional independent tail.

## Immediate Next Experiments

The next practical tools should produce compact, comparable reports:

1. **Cylinder atlas.**  A row-by-row table of top rooted joint cylinders with
   lift, integer count, symbolic count, local affine data, and cohort.
2. **Cumulative concentration.**  For each row/cohort/depth, report how much
   integer mass is captured by the top $K$ joint cylinders versus symbolic
   mass.
3. **Conditional extension tails.**  For selected cylinders, measure symbolic
   completion rates for `loss <= 2`, `loss <= 2.5`, `loss <= 3`,
   `floor >= 0.15`, and `floor >= 0.25`.
4. **Invariant grouping.**  Replace raw bit-string ranking with groups by
   short-block affine map and root residue.

The most useful falsification test is:

```text
Do integer-favored two-sided cylinders also support the low-loss tail at the
same or higher rate than random cylinders?
```

If yes, the cylinder concentration is interesting but not useful for a bound.
If no, it becomes a candidate mechanism for suppressing dangerous words.

## Current Status

The program is promising but not yet theorem-ready.

What looks solid:

- row supply drop is clean and near the row large-deviation rate;
- supplied $m$ is not AB-like and is mostly fixed-row-like;
- high floor is low Haar loss, not high $m$ alone;
- return is weakly coupled to floor/loss in current probes;
- one-sided prefix continuation is not the mechanism;
- two-sided Haar-rooted cylinders show strong integer-vs-symbolic lift.

What remains unknown:

- why the high-lift cylinders are high-lift;
- whether their lift has a clean affine/residue characterization;
- whether favored cylinders suppress or enhance low-loss completions;
- whether any of this can be turned into an exponential bound;
- how to reintroduce endpoint closure after the floor mechanism is isolated.

The next step is therefore not just more random sampling.  It is a targeted
classification of high-lift rooted cylinders and their low-loss extension
behavior.

## Data Pointers

Current local working-data reports:

- `working_data/trajectory_structure_classification_mtail_current.md`
- `working_data/symbolic_floor_structure_317_200_100k_seed20260604.md`
- `working_data/symbolic_placement_tail_317_200_100k_seed20260604.md`
- `working_data/symbolic_floor_structure_401_252_75k_seed20260604.md`
- `working_data/integer_tail_coupling_317_200_1m_seed20260605.md`
- `working_data/integer_tail_coupling_360_227_1m_seed20260605.md`
- `working_data/integer_tail_no_return_317_184_190_60k_seed20260605.md`
- `working_data/prefix_cylinder_nonconcentration_317_184_190_k6_10_seed20260605.md`
- `working_data/prefix_continuation_supply_317_184_small_seed20260605.md`
- `working_data/prefix_continuation_supply_317_190_small_seed20260605.md`
- `working_data/two_sided_cylinder_lift_317_184_H6_30k_seed20260605.md`
- `working_data/two_sided_cylinder_lift_317_190_H6_50k_seed20260605.md`

Current tools:

- `tools/trajectory_structure_classifier.py`
- `tools/trajectory_combinatorial_model.py`
- `tools/probe_symbolic_floor_structure.py`
- `tools/probe_integer_tail_coupling.py`
- `tools/probe_prefix_cylinder_nonconcentration.py`
- `tools/probe_prefix_continuation_supply.py`
- `tools/probe_two_sided_cylinder_lift.py`
- `tools/probe_cylinder_residue_supply.py`
- `tools/probe_job_queue.py`

## Log: Lemma D Algebraic Spike (2026-06-05)

The H6 lift data raises the immediate question: why are certain two-sided cylinders
high-lift?  A sampling artifact cannot be fully ruled out until there is an algebraic
account.  The candidate mechanism is root-residue supply.

### Algebraic structure of a two-sided cylinder

For a cylinder `in=a (H bits) -> out=c (K bits)` rooted at position $r$:

- The **outgoing prefix** $c$ determines the parity of $x_r, x_{r+1}, \ldots,
  x_{r+K-1}$.  Because the map alternates between $x \to x/2$ (even) and
  $x \to (3x+1)/2$ (odd), the prefix pins $x_r$ modulo $2^K$.

- The **incoming block** $a$ (run backward from $x_r$) pins $x_r$ modulo
  $3^{u_a}$, where $u_a$ is the number of odd steps in $a$.  Each odd backward
  step requires $x_{i+1} \equiv 2 \pmod{3}$, which propagates a residue
  constraint.

- Together: $x_r$ must lie in a specific residue class modulo
  $2^K \cdot 3^{u_a}$.  For $H=6$, $K=10$: modulus is at most
  $2^{10} \cdot 3^6 = 1024 \cdot 729 \approx 746{,}000$.

The **algebraic cylinder supply** is the count of admissible residue classes
within that modulus.  Cylinders with more admissible residues produce more
integer roots per unit interval, and should therefore have higher lift over
the uniform fixed-row symbolic baseline.

### Spike experiment

For the top 10 H6 high-lift cylinders and 10 random low-lift controls on
rows $(317,184)$ and $(317,190)$:

1. Enumerate admissible $x_r$ residues modulo $2^K \cdot 3^{u_a}$ by:
   - applying the forward map for each bit of $c$ from a free variable $x_r$
     and checking self-consistency;
   - applying the backward map for each bit of $a$ from $x_r$ and checking
     that each step lands in the required parity class.
2. Report residue count and compare against observed H6 lift rank.
3. Falsification criterion: if high-lift cylinders do **not** have larger
   residue supply than low-lift controls, the mechanism is not root-residue
   count and the algebraic explanation needs revision.

Tool: `tools/probe_cylinder_residue_supply.py`.

### Connection to Phase 2

If the spike confirms that residue supply predicts lift rank, then Phase 2
(algebraic classification of high-lift cylinders) reduces to:

```text
characterize which (incoming, outgoing) pairs maximize admissible residue count
subject to the Haar-root local-minimum condition.
```

The Haar-root condition adds the further requirement that $x_r$ is the local
weighted minimum of the word — i.e., the forward prefix from $x_r$ should not
fall below $x_r$ for at least the first few steps.  This is an additional
residue-level filter on top of the basic parity constraint.

## Log: Residue-Targeted Sampling (2026-06-05)

The current sampling strategy (random seeds, run full trajectory, reject on row
and cylinder) has two independent waste factors:

1. **Row miss**: most seeds do not produce a window with row $(n,u)$.  Cost:
   $\approx e^{-0.034n}$ per seed, unavoidable for a given row.
2. **Cylinder miss**: of seeds that hit the row, most do not hit the target
   cylinder.  For the top H6 cylinders the symbolic match rate is $\sim
   1/3{,}000$--$1/15{,}000$, an additional $\sim 3$--$4$ orders of magnitude.

If Lemmas A--D are assumed, waste factor 2 can be eliminated by inverting the
cylinder constraint.

### Targeted seeding procedure

Given a high-lift cylinder `in=a -> out=c`:

1. **Enumerate admissible root residues** modulo $M = 2^K \cdot 3^{u_a}$
   (same computation as the spike).
2. **Run backward $H$ steps** from $x_r$ using the inverse map for $a$.
   Because each step of the backward map is affine, this propagates the
   residue constraint from $x_r$ to $x_{r-H}$ — the window start.  The
   result is a residue class for $x_0 = x_{r-H}$ modulo $M$ (possibly
   enlarged by a factor of $2^H$ from the backward even steps).
3. **Sample $x_0$** directly from that residue class in a target size range
   (e.g., $2^{36}$ to $2^{42}$).
4. **Run forward** and verify: correct row $(n,u)$, correct rooted cylinder,
   local Haar minimum at root.

**Expected efficiency gain**: the cylinder-miss factor is eliminated by
construction.  The only remaining rejection rate is the row-supply cost
$e^{-0.034n}$ and the Haar-minimum condition.  For row $(317,200)$ the crude
estimate is $e^{-10.8} \approx 2 \times 10^{-5}$ per seed, compared with
$\approx 2 \times 10^{-5} \times 10^{-4} \approx 2 \times 10^{-9}$ for
unguided sampling.

The gain is $\sim 3$--$4$ orders of magnitude — enough to make large
cylinder-conditioned integer samples practical.

### Why this is cleaner for Phase 3

Targeted seeding produces integer samples that satisfy the cylinder condition
**by construction**, not by rejection.  This means:

- Phase 3 (low-loss extension tail measurement) does not need to distinguish
  "hit the cylinder by accident" from "was seeded into the cylinder."
- The resulting integer sample is unbiased within the cylinder, making the
  comparison to unconditioned symbolic floor/loss baselines cleaner.

### Dependency

Targeted seeding assumes the algebraic spike has confirmed which residue
classes correspond to high-lift cylinders.  If the spike is negative
(residue supply does not predict lift), the seeding targets are wrong and
a different mechanism must be found before seeding is useful.

The proposed work order is therefore:

1. **Residue-supply spike** (`probe_cylinder_residue_supply.py`): check that
   high-lift cylinders have larger algebraic residue supply.
2. **If confirmed**: extend the spike tool to enumerate window-start residue
   classes and add a targeted seeder to the probe infrastructure.
3. **Run Phase 3** with cylinder-seeded integer samples instead of
   rejection-filtered random seeds.

## Log: Simple Residue-Supply Spike Is Negative (2026-06-05)

The first residue-supply check is clarifying but negative for the simplest
mechanism.

Report:

- `working_data/cylinder_residue_supply_h6_named_1k_controls_seed20260605.md`

For the named H6 high-lift cylinders, the common-box count modulo
$2^K3^H$ is:

```text
incoming ones = 1  => common supply 243
incoming ones = 2  => common supply 81
```

Random symbolic controls on row $(317,184)$ show the same deterministic
pattern:

| incoming ones | count | mean | q50 | q90 | max |
|---:|---:|---:|---:|---:|---:|
| $0$ | $307$ | $729$ | $729$ | $729$ | $729$ |
| $1$ | $562$ | $243$ | $243$ | $243$ | $243$ |
| $2$ | $131$ | $81$ | $81$ | $81$ | $81$ |

After matching incoming odd count, every named high-lift cylinder has
matched-control percentile $0.0\%$ because the count is not elevated within
its incoming-ones class.  The raw Spearman correlation between lift and common
supply is only a byproduct of the small named list mixing incoming ones.

Conclusion:

```text
two-sided lift is not explained by raw admissible root-residue count.
```

This does not kill the algebraic program.  It narrows it.  The next viable
mechanisms are:

1. **Root-placement compatibility:** the cylinder may be common as a parity
   residue but rare/common after requiring the root to be the Haar minimum.
2. **Extension compatibility:** the cylinder may condition the remaining word
   toward or away from low Haar loss.
3. **Integer-tree measure bias:** actual forward trajectories may sample
   residue classes inside a cylinder nonuniformly, so residue count alone is
   too coarse.

The targeted-seeding idea should therefore wait.  It needs a sharper target
than raw root-residue count, probably a combined condition:

```text
two-sided parity cylinder
  + Haar-root placement
  + low-loss extension tail.
```

## Log: Extension-Tail Pilot (2026-06-05)

After the simple residue-supply count failed, a new probe was added:

- `tools/probe_cylinder_extension_tail.py`

It fixes a rooted two-sided cylinder by construction:

```text
word = outgoing prefix + random middle completion + incoming block
```

Then it measures:

- whether the proposed root remains the Haar minimum;
- whether the canonical Haar-rooted word still has the same cylinder;
- low-loss rates `loss <= 2`, `loss <= 2.5`, `loss <= 3`;
- high-floor rate `floor >= 0.15`;
- joint root-minimum plus low-loss/high-floor rates.

Pilot reports:

- `working_data/cylinder_extension_tail_317_184_pilot_seed20260605.md`
- `working_data/cylinder_extension_tail_317_190_pilot_seed20260605.md`

Early read:

```text
low-loss extension rates alone do not distinguish the named high-lift
cylinders strongly from matched controls;
root-placement compatibility is sparse and block-specific.
```

Examples:

| row/spec | root=min | loss $\le 3$ | root & loss $\le 3$ |
|---|---:|---:|---:|
| $(317,184)$ `001000 -> 1110011000` | $0.078$ | $0.024$ | $0.002$ |
| $(317,184)$ `010000 -> 1101011111` | $0.141$ | $0.032$ | $0.006$ |
| $(317,190)$ `100000 -> 1100101010` | $0.131$ | $0.053$ | $0.004$ |
| $(317,190)$ `011000 -> 1111000101` | $0.036$ | $0.069$ | $0.005$ |

Some matched controls have comparable or better raw low-loss rates.  Some also
have comparable root-minimum rates when their incoming/outgoing shape is close.
So the next mechanism is probably not:

```text
fixed cylinder => unusually rich symbolic low-loss extensions.
```

The more precise target is now:

```text
integer trajectory supply selects a biased subset of rooted-cylinder
completions, and that bias is not captured by uniform symbolic completion
inside the same short cylinder.
```

This points to a sharper next probe: compare actual integer completions inside
a high-lift cylinder against uniform symbolic completions inside the same
cylinder, rather than comparing the cylinder alone to matched symbolic
controls.  The possible algebraic object is a measure bias inside the cylinder,
not the cylinder's raw residue count or raw symbolic extension tail.

## Rethink After The First Negatives

The residue and extension pilots rule out the easiest cylinder stories, but
they do not fully rule out the integer-tree program.  The viable options are
now narrower:

1. **Same-cylinder integer bias.**  Compare actual integer-supplied completions
   inside a named Haar-rooted cylinder against uniform symbolic completions
   that canonicalize to the same cylinder.  This tests whether the integer tree
   changes the measure inside the cylinder, rather than whether the cylinder
   itself is special.
2. **Root-placement DP.**  Treat the Haar-root condition as a conditioned
   cyclic walk / ballot event.  Model
   `fixed incoming/outgoing block + random middle | proposed root is minimum`
   by dynamic programming instead of seed sampling.
3. **Conditioned Haar-cascade tails.**  Use the Haar recurrence side to compute
   fixed-row low-loss tails conditioned on rooted cylinders.  This may give a
   symbolic non-concentration theorem even if integer supply is only a weak
   overlay.
4. **Broad non-concentration theorem.**  If cylinder details stay messy, return
   to the broader empirical facts: row supply follows a large-deviation law,
   $m$ supply is fixed-row-like, and high floor is a low-Haar-loss tail.  A
   useful result may be a non-concentration/equidistribution theorem rather
   than an explicit favored-cylinder obstruction.
5. **Negative theorem as progress.**  If integer supply remains close to
   fixed-row symbolic baselines after the right conditioning, record that as a
   negative structural theorem: integer trajectories do not appear to feed the
   symbolic high-floor frontier.

The immediate next pass is option 1.  If actual integer completions inside the
same canonical cylinder look like uniform symbolic completions, the current
cylinder route should be deprioritized.  If they differ, the object to model is
the integer-tree measure within a rooted cylinder.

## Log: Same-Cylinder Integer Bias Is Positive (2026-06-05)

Tool:

- `tools/probe_cylinder_integer_bias.py`

Reports:

- `working_data/cylinder_integer_bias_317_184_30k_seed202606062.md`
- `working_data/cylinder_integer_bias_317_190_50k_seed202606063.md`

This probe performs the fairer comparison suggested above:

```text
actual integer completions whose Haar-rooted cylinder matches target
  vs
uniform symbolic completions that canonicalize to the same target cylinder.
```

The result revives the cylinder route in a narrower form.  Raw residue count
and raw symbolic extension tails failed, but the **integer measure inside the
same canonical cylinder** is not behaving like uniform symbolic completion.

Representative rows:

| row/spec | int n | sym n | int loss $\le 3$ | sym loss $\le 3$ | int floor $\ge 0.15$ | sym floor $\ge 0.15$ |
|---|---:|---:|---:|---:|---:|---:|
| $(317,184)$ `010000 -> 1101011111` | $24$ | $3483$ | $0.792$ | $0.0178$ | $0$ | $0.00488$ |
| $(317,184)$ `011000 -> 1111010101` | $36$ | $192$ | $1.000$ | $0.255$ | $1.000$ | $0.0833$ |
| $(317,190)$ `100000 -> 1100101010` | $12$ | $2767$ | $0.750$ | $0.0333$ | $0$ | $0.0148$ |
| $(317,190)$ `011000 -> 1111000101` | $11$ | $615$ | $1.000$ | $0.172$ | $0$ | $0.0894$ |

There are also neutral controls inside the named set:

```text
`110000 -> 1111000001` and `101000 -> 1011100001`
look closer to symbolic after same-cylinder conditioning.
```

Current interpretation:

```text
integer supply does not merely choose a high-lift cylinder;
inside some cylinders, it selects a very nonuniform subset of completions,
and that subset is strongly biased toward low Haar loss.
```

This is not yet a bound mechanism, because the bias currently points in the
dangerous direction for low loss.  But it is a real object: the integer tree
measure inside a rooted cylinder.  The next theoretical question is why the
integer tree selects those completions.  Possible explanations:

1. hidden longer-prefix / longer-incoming cylinder constraints;
2. residue-class bias inside the short cylinder rather than residue-count bias;
3. a return/survival conditioning effect from stopping at floor $2^{12}$;
4. an implicit prefix-walk/root-placement bias from actual forward trajectories.

The next empirical pass should increase cylinder depth or add longer-context
features to the same-cylinder comparison.  If the integer-vs-symbolic bias
disappears after conditioning on a longer rooted context, then the mechanism is
finite-context tree structure.  If it persists, then the measure bias is deeper
than the current local cylinder.

## Log: First Independent Review Synthesis (2026-06-06)

Four read-only reviewers were asked to examine the current integer-tree,
cylinder, Haar/cascade, Hercher, and torus-closure work.  The first pass was
useful but mostly data-facing; preserve it as a tactical checkpoint rather than
as a final theory map.

Consensus points:

1. `$m$` is useful as a null-model and diagnostic coordinate, but the current
   evidence does not make it the active bounding lever.
2. Haar/recurrence quantities are best viewed as **mass-placement coordinates**:
   active `$H$`, prefix excursion, weighted loss, top-term concentration, and
   effective term count should be recorded beside integer-supply data.
3. Integer tree / rooted cylinder supply is a separate **admissibility/supply
   layer**.  It appears to select a nonuniform subset of symbolic completions,
   and that selection can enhance low-loss completions.
4. `Xi/R` from the torus closure identity is a separate **cycle-closure quality
   axis**.  Good endpoint near-return `$Q$` can have tiny `Xi/R`, so `$Q$` alone
   is not cycle-like.
5. The Hercher-compatible object is probably the local-minimum affine system,
   not raw `$D \mid \rho$`, raw `$Q_{\text{odd}}$`, or isolated `$m$`:

```math
x_{i+1} = \frac{3^{k_i}x_i+c_i}{2^{k_i+\ell_i}}
```

   with positivity, integrality, local-minimum ordering, and global closure
   imposed together.
6. The major methodological risk is treating sampled integer windows as proxies
   for hypothetical cycles.  Cycle candidates need additional filters:
   local-minimum affine feasibility, additive closure correction, and control of
   steep descents.

Tactical recommendations worth carrying forward:

1. Split the Xi-aware data by `Xi/R` quantiles and test correlations with
   floor, weighted loss, endpoint `$Q$`, cylinder key, and correction
   concentration in small odd values.
2. Add recurrence metrics as first-class report fields beside
   `floor/loss/Q/Xi`: active `$H$`, max prefix excess, top term share, and
   effective term count.
3. Run honest holdout cylinder tests: discover top cylinders on one seed block
   and evaluate low-loss/high-floor behavior on disjoint seeds.
4. Test compressed cylinder classifiers using incoming block type, outgoing
   prefix type, local root-minimum compatibility, and local height delta.
5. Begin local-minimum affine feasibility probes for dangerous high-floor /
   low-loss / high-`Xi/R` candidates.

The next review round should be broader and more theoretical: look for
alternative mathematical channels, analogies, obstructions, and proof
frameworks that could connect integer supply, Haar/cascade placement, and the
torus closure identity without merely recommending more descriptive statistics.

## Log: Broad Theory Review Synthesis (2026-06-06)

A second four-reviewer pass was requested because the first pass was too
data-facing.  The broad prompt asked for theoretical underpinnings, novel
frameworks, possible proof channels, and attendant experiments along the
current integer-supply / Haar-cascade / torus-closure line.

The reviews converged on a layered model:

```text
conditioned symbolic bridge
  -> exponential-prefix / Haar functional
  -> integer-tree change of measure
  -> local-minimum affine feasibility
  -> torus additive-closure budget
```

In this view, the current objects are not competing explanations.  They are
simultaneous constraints on a hypothetical cycle.

### Theoretical Reframings

1. **Conditioned bridge / Vervaat excursion model.**  A fixed row $(n,u)$ is a
   bridge with fixed step counts.  Rooting at the Haar minimum resembles the
   Vervaat transform from a bridge to an excursion or meander.  Low Haar loss /
   high floor becomes a small weighted-excursion-area event.

2. **Exponential functional / small-ball model.**  The recurrence coordinate

```math
H(a)=\frac13\sum_j (1-2a_j)\frac{3^{p_j}}{2^j}
```

   is a signed exponential-prefix functional, not a generic random walk.  This
   suggests lacunary Littlewood-Offord, small-ball, anti-concentration,
   martingale, or extremal-rearrangement tools for symbolic high-floor tails.

3. **Integer supply as a change of measure.**  Integer-supplied words should be
   compared against symbolic fixed-row words by a Radon-Nikodym-like tilt:

```text
d(integer-tree measure) / d(symbolic fixed-row measure).
```

   Candidate models for this tilt include a modular inverse-tree measure, a
   hidden Markov/automaton measure, a Gibbs energy measure on rooted words, a
   Doob-transformed survival-conditioned branching process, a renewal process
   around the Haar root, or a size-biased Haar cascade.

4. **Transfer-operator / thermodynamic formalism.**  If the integer-tree tilt
   is finite-context or approximately finite-context, then low-loss and
   closure-capable word classes may be studied by pressure or spectral-radius
   bounds rather than by ad hoc tables.

5. **Correction-budget obstruction.**  The torus identity `Xi = R` gives an
   exact additive correction budget.  High-floor Haar words may keep values too
   large, making `Xi` too small.  To repair this, a cycle would need steep
   descents or many small odd values.  This suggests an incompatibility:

```text
high Haar floor / low loss
  + local-minimum order
  + no steep descent
  => Xi < R.
```

6. **Convex/log-minima feasibility.**  Treat local minima as
   `$s_i=\log_2 x_i$`.  Hercher-style affine block transitions and ordering
   become constraints in log-minima space, while `Xi = R` becomes a reciprocal
   load constraint.  A relaxed feasibility problem might already expose the
   obstruction before integrality is imposed.

7. **2-adic / real mismatch.**  Finite parity cylinders are abundant
   2-adically, but simultaneous real scale control, Haar placement, and torus
   closure are narrow.  This suggests an adelic-style incompatibility: easy
   local parity realizability does not imply real cycle closure.

### Proof Channels That Would Matter

The strongest possible cycle-facing theorem would not merely say that high
floor is rare symbolically.  It would say that cycle-admissible integer words
cannot simultaneously satisfy:

```text
near-critical row
+ high floor / low Haar loss
+ adequate Xi/R additive closure
+ local-minimum affine/order feasibility
```

except in a class whose count decays faster than the remaining Hercher-style
allowance.

The most promising proof channels are:

1. a symbolic bridge / weighted-excursion small-tail theorem for Haar placement;
2. an absolute-continuity or bounded-tilt theorem comparing integer-tree measure
   to symbolic fixed-row measure on dangerous Haar classes;
3. a finite-state transfer-operator model if cylinder lift is compressible;
4. a correction-budget theorem showing high `Xi/R` forces steep descent or small
   odd values incompatible with high-floor local-minimum order;
5. an affine-cocycle feasibility theorem in local-minimum space that forces
   scale growth or reciprocal-load failure.

### Main Obstructions

1. Forward integer windows are not cycles; they may reflect survival-conditioned
   sampling rather than cyclic admissibility.
2. Integer-tree bias currently enhances some dangerous low-loss completions, so
   supply structure is real but not automatically suppressive.
3. Steep descents are the central loophole in the torus budget argument: small
   values can contribute enough reciprocal mass even when most of the word has
   high floor.
4. The integer-tree measure may have long memory.  If finite-context cylinder
   conditioning never absorbs the bias, transfer-operator simplifications may
   require a large or growing state space.
5. Relaxed real/log/convex feasibility may be too weak unless it exposes an
   obstruction before integrality.

### Theory-Testing Experiments

1. **Change-of-measure / Gibbs tilt test.**  Estimate `integer/symbolic` lift as
   a function of Haar loss, active `$H$`, prefix excursion, term concentration,
   root context, and survival-floor fields.  Test whether `log lift` is
   approximately additive and transferable across rows.

2. **Finite-state compression test.**  Predict cylinder lift from short hidden
   state features: incoming one count, suffix run, outgoing prefix, root-minimum
   status, local height delta, residue/scale bands.  Good holdout prediction
   would support automaton or transfer-operator work.

3. **Ladder / excursion test.**  Root supplied and symbolic words at the Haar
   minimum and compare excursion lengths, heights, weighted areas, and
   root-adjacent run renewal statistics.

4. **Survival-bias test.**  Vary scan range, `stop_below`, and `max_steps`.
   Strong changes in cylinder lift would mean the current integer law is partly
   a forward-window visibility law.

5. **Inverse-tree vs forward-window test.**  Compare the same rows and rooted
   cylinders under inverse-tree generation and forward trajectory windows.
   Agreement would identify a genuine integer-tree measure rather than a
   scanning artifact.

6. **Xi budget / descent profile test.**  Rank completed Xi-aware records by
   `Xi/R`.  Measure small odd minima, correction top-1/top-5 concentration, and
   steep prefix descents.  The key question is whether nontrivial closure
   correction is incompatible with high floor and local-minimum order.

7. **Relaxed affine feasibility pilot.**  Build a toy optimizer over log local
   minima to maximize available `Xi` or minimize scale subject to run-block
   affine/order constraints.  If the relaxed problem cannot satisfy high floor
   and `Xi = R`, the obstruction is strong.  If it can, inspect extremizers.

8. **Template / extremal stability test.**  Measure distances from dangerous
   supplied words to AB, Christoffel, local-ladder, and empirical high-lift
   templates.  A stability theorem is plausible only if dangerous words cluster
   near a small template family.

Current ranking after the broad review:

1. **Correction-budget / local-minimum obstruction** is the most cycle-facing
   and Hercher-compatible path.
2. **Integer supply as change of measure** is the best way to understand the
   cylinder discoveries structurally.
3. **Conditioned bridge / excursion-area theory** is the cleanest symbolic Haar
   theory and may provide the baseline rate function.
4. **Transfer operator / finite-state compression** is attractive if experiments
   show finite-context absorption.
5. Pure `$m$`, raw residue counts, and raw endpoint `$Q$` remain diagnostic but
   are not currently the main theoretical channels.

## Log: Ranked Work Order (2026-06-06)

The next work order should rank by intuitive chance of proof-useful control and
by proof-structure difficulty.  Probe difficulty is secondary as long as each
step has a falsifiable hour-scale computation.

1. **Xi budget vs descent / local-minimum order.**  Highest priority.  This
   uses the exact cycle identity `Xi = R` and asks whether nontrivial closure
   correction forces small odd values or steep descents incompatible with
   high-floor / low-loss / local-minimum structure.  Proof difficulty looks
   medium; likelihood of useful control is high.
2. **Integer supply as change of measure.**  Model the cylinder discoveries as
   a tilt from symbolic fixed-row measure to integer-tree measure.  Proof
   difficulty is medium-high, but likelihood of structural understanding is
   high.
3. **Conditioned bridge / Haar excursion-area baseline.**  Treat fixed-row
   Haar-rooted words as rooted bridges and low loss as weighted excursion area.
   This is likely the cleanest symbolic baseline.  Standalone cycle impact is
   limited, but it can supply the rate function for other layers.
4. **Finite-state / transfer-operator compression.**  Pursue if finite-context
   features explain cylinder lift on holdout rows or depths.  Potential payoff
   is high, but proof difficulty rises sharply if the state grows with row
   length.
5. **Local-minimum affine feasibility overlay.**  Hercher-native and important,
   but probably most useful after the Xi and Haar layers identify dangerous
   profiles.  Alone it may reproduce known admissibility complexity.
6. **Template / extremal stability.**  Cheap to falsify: if dangerous words are
   close to AB, Christoffel, local-ladder, or empirical high-lift templates,
   stability could simplify the count.  If they are diverse, deprioritize.
7. **Raw `$m$`, raw residue, and raw endpoint `$Q$`.**  Keep as diagnostics.
   Current evidence does not support these as primary control mechanisms.

Immediate next action: implement the Xi budget vs descent/local-minimum probe
and apply it to the completed Xi-aware rows.  The first question is whether
high `Xi/R` windows are forced into small odd minima, concentrated correction
shares, steep descents, or local-minimum profiles that are incompatible with
high Haar floor.

## Log: Xi Budget vs Descent Pilot (2026-06-06)

Tool:

- `tools/probe_xi_descent_obstruction.py`

Tests:

- `tests/test_probe_xi_descent_obstruction.py`

Report:

- `working_data/xi_descent_obstruction_317_184_190_50k_seed20260606.md`
- `working_data/xi_descent_obstruction_317_184_190_50k_seed20260606.csv`

Pilot command:

```bash
uv run python tools/probe_xi_descent_obstruction.py \
  --row 317,184 --row 317,190 \
  --scan 38:96:50000 \
  --floor-bits 12 \
  --max-steps 26000 \
  --output working_data/xi_descent_obstruction_317_184_190_50k_seed20260606.md \
  --csv-output working_data/xi_descent_obstruction_317_184_190_50k_seed20260606.csv \
  --seed 20260606
```

Focused checks passed:

```bash
uv run ruff check tools/probe_xi_descent_obstruction.py tests/test_probe_xi_descent_obstruction.py
uv run pytest tests/test_probe_xi_descent_obstruction.py
```

Pilot shape:

| row | matched | top `Xi/R` | all median `Xi/R` | high-floor top `Xi/R` | top-record odd-min bits |
|---|---:|---:|---:|---:|---:|
| $(317,184)$ | $4332$ | $5.28\times 10^{-5}$ | $1.00\times 10^{-10}$ | $2.32\times 10^{-5}$ for floor $\ge 0.15$ | about $12.1$-$13.3$ |
| $(317,190)$ | $772$ | $8.29\times 10^{-5}$ | $1.43\times 10^{-11}$ | $3.56\times 10^{-6}$ for floor $\ge 0.15$ | about $12.4$-$15.9$ |

Interpretation:

1. The highest `Xi/R` windows are still extremely far from cycle closure:
   `Xi/R` is only about $10^{-4}$ at the top of this pilot.
2. The windows with the largest `Xi/R` are supplied by very small odd values,
   with odd minima near $2^{12}$-$2^{13}$.  This is exactly the correction-budget
   mechanism predicted by the broad review: reciprocal mass comes from steep
   descents to small odd values.
3. High-floor / low-loss windows do not automatically carry meaningful
   `Xi/R`.  In row $(317,190)$, the floor $\ge 0.2$ / loss $\le 2.5$ records have
   `Xi/R` near $6\times 10^{-15}$, despite strong Haar placement.
4. The intersection of high floor and relatively high `Xi/R` exists, but only
   at much lower `Xi/R` and with visible descent to small odd values.  This
   supports the obstruction framing: cycle-capable correction appears to demand
   a descent profile, not merely a good Haar floor.
5. The top-record table shows overlapping windows from the same seeds, so
   larger runs should track unique-seed / effective-sample diagnostics before
   overinterpreting counts.

Next: scale the same probe to the existing broad-search size and then split by
`Xi/R` quantiles against descent depth, odd minimum, high-floor/loss thresholds,
and local-minimum count.  If the pattern persists, the next theoretical object
is a correction-budget lemma: nontrivial `Xi/R` requires small odd minima or
steep descent that must be reconciled with local-minimum affine order.

## Log: Algebraic Correction-Budget Caps (2026-06-06)

Reusable algebra:

- `collatz/correction_budget.py`

Probe:

- `tools/probe_correction_budget_bounds.py`

Tests:

- `tests/test_correction_budget.py`
- `tests/test_probe_correction_budget_bounds.py`

Reports:

- `working_data/correction_budget_bounds_317_184_190_20k_seed20260606.md`
- `working_data/correction_budget_bounds_317_200_50k_seed20260606.md`

The algebraic model is independent of near-return sampling.  It uses only the
cycle identity:

```math
\Xi=\sum_{j:\text{odd}}\log_2\!\left(1+\frac{1}{3N_j}\right)=R(n,u).
```

### Row-Only Cap

If every odd value is at least `$M$`, then

```math
\Xi \le u\log_2\!\left(1+\frac{1}{3M}\right).
```

Therefore any cycle, or any window with `Xi/R >= alpha`, must have

```math
M \le \frac{1}{3(2^{\alpha R/u}-1)}.
```

This gives a necessary low-value budget, not a near-return heuristic.  For
`alpha = 1`, it is a cycle obstruction.

### Run-Profile Local-Minimum Cap

A sharper Hercher-facing version uses one-runs.  In a run starting from local
minimum `$y$`, the odd values before the odd steps are

```math
T^t(y),\qquad T(x)=\frac{3x+1}{2},\qquad t=0,\ldots,k-1.
```

For a one-run profile `(k_i)`, if every local minimum is at least `$M$`, then

```math
\Xi
\le \sum_i\sum_{t=0}^{k_i-1}
   \log_2\!\left(1+\frac{1}{3T^t(M)}\right).
```

The probe numerically inverts this monotone bound to get the largest
local-minimum floor compatible with `Xi = R` for that run profile.

### Pilot Results

For rows already in the Xi/descent scan:

| row | row cap bits for `Xi=R` | typical actual odd-min excess | high-floor actual excess |
|---|---:|---:|---:|
| $(317,184)$ | $1.73$ | median about $26.5$ bits above cap | floor $\ge 0.2$ about $56$-$58$ bits above cap |
| $(317,190)$ | $2.48$ | median about $29.1$ bits above cap | floor $\ge 0.2$ about $42.9$ bits above cap |

These rows are not near enough to the critical slope for the row cap to be
subtle, but they show the mechanism clearly: high Haar floor can be
algebraically far from closure-budget capable.

The near-critical row $(317,200)$ is more informative:

| row | row cap bits for `Xi=R` | matched windows in 50k scan | actual odd-min excess | profile local-min excess |
|---|---:|---:|---:|---:|
| $(317,200)$ | $13.65$ | $3$ | about $9.79$ bits above cap | about $10.43$ bits above profile cap |

Thus even when the row-only cap is around `$2^{13.65}$`, the supplied exact-row
windows found in the pilot remain roughly ten bits too high in their odd/local
minimum scale to have meaningful closure budget.  Their profile-bound `Xi/R`
is below $10^{-3}$, while actual `Xi/R` is about $2.8\times 10^{-5}$.

### Falsifiable Hypothesis

For near-critical rows, high Haar floor / low weighted loss and closure budget
are separated by a low-value requirement:

```text
Xi/R close to 1
  => odd minimum and at least one local minimum are below the algebraic row/run cap
  => the trajectory must contain a steep descent into the correction scale.
```

The useful proof path would show that such descents are incompatible with the
local-minimum affine/order constraints needed by a nontrivial cycle, or that
the class satisfying both conditions has sufficiently small entropy.

The next computational step is not more generic near-return search.  It is to
stress this cap gap on more near-critical rows and on any saved high-`Q` or
high-floor candidates, especially rows where the row cap grows with small
`R/u`.  The probe should also cache run-profile caps; the first implementation
now does this because run profiles repeat heavily.

## Log: Correction-Budget Near-Critical Panel Started (2026-06-06)

The next probe broadens the algebraic correction-budget cap across record
positive near-critical rows:

| row | `R` | row cap bits for `Xi=R` |
|---|---:|---:|
| $(65,41)$ | $0.01654$ | $10.22$ |
| $(149,94)$ | $0.01352$ | $11.71$ |
| $(233,147)$ | $0.01051$ | $12.72$ |
| $(317,200)$ | $0.00750$ | $13.65$ |
| $(401,253)$ | $0.00449$ | $14.73$ |

Queued job:

```bash
uv run python tools/probe_job_queue.py submit \
  --name correction-budget-panel-65-401-50k \
  --cmd "uv run python tools/probe_correction_budget_bounds.py \
    --row 65,41 --row 149,94 --row 233,147 --row 317,200 --row 401,253 \
    --scan 20:96:50000 \
    --floor-bits 12 \
    --max-steps 30000 \
    --output working_data/correction_budget_bounds_panel_65_401_50k_seed20260606.md \
    --seed 20260606"
```

The point is to distinguish:

1. a purely row-driven obstruction, where row caps are already far below
   supplied odd minima;
2. a run-profile obstruction, where the row cap is plausible but the observed
   one-run profile forces a smaller local-minimum cap;
3. an integer-supply obstruction, where near-critical exact-row windows become
   too sparse before high-floor / closure-budget intersections can be sampled.

## Log: Correction-Budget Hypothesis Refinement (2026-06-06)

A small exact check sharpened the interpretation of the correction-budget cap.
The initial intuition was that the cap might directly obstruct high Haar floor.
That is too strong.

For record positive near-critical rows, the row-only cap from `Xi = R` sits
only about half a bit above the AB cycle-coordinate minimum:

| row | cap bits | AB min coordinate bits | cap - AB min bits |
|---|---:|---:|---:|
| $(5,3)$ | $2.516$ | $2.202$ | $0.315$ |
| $(8,5)$ | $4.992$ | $4.617$ | $0.375$ |
| $(27,17)$ | $7.197$ | $6.755$ | $0.442$ |
| $(46,29)$ | $8.594$ | $8.139$ | $0.454$ |
| $(65,41)$ | $10.219$ | $9.760$ | $0.459$ |
| $(149,94)$ | $11.707$ | $11.241$ | $0.466$ |
| $(233,147)$ | $12.715$ | $12.247$ | $0.468$ |
| $(317,200)$ | $13.647$ | $13.178$ | $0.469$ |

For small exact rows, AB-like words are the highest minimum-coordinate words
and already lie just below the row cap.  Thus:

```text
correction-budget cap alone
  does not beat the AB/high-floor symbolic frontier.
```

What the cap does explain is why high-scale integer trajectory windows with
good word placement are not cycle-like: their actual odd/local minima can sit
tens of bits above the correction scale, so `Xi/R` is tiny.  But a true cycle
would not use that arbitrary trajectory scale; its scale is fixed by
`rho(b)/D`.

This changes the hypothesis stack:

1. **Window-scale diagnostic.**  `Xi/R` separates ordinary supplied trajectory
   windows from cycle-scale realizations.  It is useful for not overreading
   near-return windows.
2. **Word-scale obstruction must use integrality.**  Since high-floor AB-like
   rational cycle coordinates are already near the cap, a proof must explain
   why those rational coordinates are not positive integers, or why local
   affine/integrality constraints cannot glue at that scale.
3. **Local-minimum affine order remains the bridge.**  The promising algebraic
   object is not the row cap by itself, but the simultaneous system:

```text
high Haar floor / high candidate coordinate
  + exact integer scale x = rho(b)/D
  + local-minimum affine ordering
  + Xi = R automatically at that scale
```

   The obstruction has to come from integer admissibility, block congruence,
   or local-to-global affine feasibility, not from the correction budget alone.
4. **Integer supply remains informative but indirect.**  Actual trajectories
   show which word/scale combinations appear naturally.  Their failure to sit
   at the cycle correction scale is negative evidence about near-return
   proxies, not a theorem against hypothetical cycles.

Small falsifiable next hypotheses:

1. **AB-envelope equivalence hypothesis.**  Along record near-critical rows,
   the row cap and AB minimum coordinate differ by a bounded constant
   (empirically about $0.47$ bits).  If true, correction-budget scale is another
   expression of the AB/Haar envelope.
2. **Scale-gap hypothesis.**  For supplied integer windows, actual local minima
   exceed the candidate cycle-coordinate scale by a large row-dependent gap;
   high-floor windows have especially large gaps unless they descend sharply.
3. **Integrality bottleneck hypothesis.**  Words whose candidate coordinate is
   near the AB envelope rarely satisfy `D | rho`; among those that do, local
   affine order or block constraints should force lower floor or special run
   profiles.

The next small probe should therefore compare, per supplied word:

```text
actual local-minimum scale
vs
candidate cycle-coordinate scale rho(b)/D
vs
AB envelope / row cap scale.
```

That is more cycle-facing than generic near-return testing and directly asks
whether supplied integer windows are far from their own rational cycle scale.

## Log: Candidate-Scale Gap Hypothesis (2026-06-06)

Exact small-row checks confirm that the AB floor ratio is the same as the
candidate minimum-coordinate ratio:

```text
floor_ratio(b) = min_cycle_coordinate(b) / min_cycle_coordinate(AB row).
```

This held to floating precision on exact rows $(8,5)$, $(10,6)$, and $(15,9)$.
Therefore we can estimate a supplied window's rational cycle scale without
computing huge `rho/D` values:

```text
candidate_min_bits(b)
  = AB_min_bits(row) + log2(floor_ratio(b)).
```

The immediate small-data hypothesis is:

```text
integer-supplied windows are usually far above their own candidate cycle scale;
high Xi/R windows reduce this gap by descending, but remain well above scale.
```

On the completed 250k Xi/descent CSV:

| row | records | scale-gap median | scale-gap q90 | top `Xi/R` 1% median gap | floor $\ge 0.15$ median gap |
|---|---:|---:|---:|---:|---:|
| $(317,184)$ | $23295$ | $33.9$ bits | $57.7$ bits | $16.0$ bits | $33.1$ bits |
| $(317,190)$ | $3765$ | $38.2$ bits | $61.2$ bits | $14.2$ bits | $37.0$ bits |

This is a cleaner formulation than near-return quality:

```text
actual local-minimum scale
  - candidate rational cycle scale
```

If the gap is large, the observed window is not close to the scale at which its
word could close as a cycle, regardless of endpoint return.  High `Xi/R`
appears to be a descent proxy: it shrinks the scale gap, but in the current
data does not come close to eliminating it.

Next small probes:

1. Add this scale-gap field directly to future reports.
2. Compute it for the near-critical panel rows, especially $(65,41)$ and
   $(317,200)$ where saved positive near-return witnesses exist.
3. Ask whether high floor and small scale gap can coexist under integer supply.
   If not, the obstruction becomes:

```text
high Haar floor
  + actual integer supply
  + actual scale near rho/D
```

   is sparse or structurally constrained.

## Log: Creative Correction-Budget Review Synthesis (2026-06-06)

Four independent reviews of the correction-budget thread converged on the same
refinement:

```text
near-return quality is not the central object;
scale compatibility of the word's rational cycle candidate is.
```

For a word $b$ in row $(n,u)$, the candidate cycle scale is governed by
$\rho_{\min}(b)/D(n,u)$.  A supplied integer window also has an actual local
minimum scale.  The key diagnostic is therefore:

```text
scale_gap
  = log2(actual local minimum)
    - log2(candidate rational cycle minimum).
```

This separates three effects that previous probes mixed together:

```text
symbolic Haar/rho geometry:
  which words have favorable candidate cycle scale?

integer tree supply:
  where does the integer trajectory tree realize those words?

correction budget:
  does the realized scale supply enough reciprocal mass for Xi = R?
```

The reviews also clarified a trap.  For an exact rational cycle coordinate,
the identity `Xi = R` is not an extra independent test; it is tied to the same
cycle equation.  Correction budget becomes useful when paired with actual
integer scale, integrality, affine order, or local block gluing constraints.

### Mechanism Split

The next probes should distinguish these mechanisms:

```text
scale obstruction:
  supplied windows sit too high above their own candidate cycle scale.

placement obstruction:
  windows can hit candidate scale, but Haar floor or local ordering collapses.

correction-distribution obstruction:
  windows hit scale and floor, but Xi is too concentrated or too small.

sampling-law obstruction:
  forward trajectory windows do not represent cycle-relevant integer supply.
```

### Ranked Hypotheses

1. **Word-only candidate correction budget.**  Replace actual odd values by
   candidate cycle values $\rho_j(b)/D$ and compute

```math
\Xi_{\text{cycle}}(b)
  =
  \sum_{j:\text{odd}}
  \log_2\!\left(1 + \frac{D}{3\rho_j(b)}\right).
```

   If high-floor / low-loss words already fail a word-only correction test
   unless they have steep candidate-scale descents, the thread moves from
   sampled trajectory statistics into algebraic $\rho$ space.  This is the
   cleanest next small hypothesis because it directly tests whether the
   obstruction can be made word-only.

2. **Scale-gap conditioning.**  Bin saved records by scale gap, for example
   $\le 4,8,12,16,24,32$ bits, and report floor, loss, `Xi/R`, correction
   concentration, row, and cylinder type.  This tests whether small scale gap
   automatically improves `Xi/R`, whether it destroys high floor, or whether
   dangerous witnesses actually exist.

3. **High `Xi/R` concentration.**  Test whether high `Xi/R` is carried by a few
   descent minima.  Measure top-1 and top-5 correction shares, odd-min bits,
   and the local block context around the correction source.  A diffuse
   high-`Xi/R` witness would falsify this model.

4. **Affine/integrality bottleneck.**  For dangerous words, compute the
   rational local-minimum vector, denominator or integrality multiplier, block
   order margins, and local gluing defects.  The proof-facing hope is:

```text
high floor / AB-scale candidate
  gives a good relaxed real solution,
  but a poor integer affine cycle.
```

5. **Cylinder versus scale-gap law.**  For high-lift Haar-rooted cylinders,
   measure whether the cylinder reduces scale gap or only improves floor/loss.
   If one cylinder class improves Haar placement while another improves scale
   placement, the obstruction may be incompatibility between two favorable
   tails.

6. **Forward versus inverse-tree sampling.**  Compare scale-gap distributions
   from forward windows and inverse-tree generated windows for the same row and
   cylinder class.  If inverse sampling produces many near-scale high-floor
   words, forward scans are a biased proxy; if not, the scale gap is more
   plausibly intrinsic to integer supply.

### Candidate Lemma Shapes

The most accessible algebraic lemma appears to be a scale-gap bound:

```math
M \ge 2^g \frac{\rho_{\min}(b)}{D}
  \quad\Longrightarrow\quad
  \Xi/R \lesssim C(b)2^{-g}.
```

This would formalize the observed fact that supplied windows far above their
candidate cycle scale cannot supply enough reciprocal correction.  It is not a
cycle exclusion by itself, but it makes the scale-gap statistic mathematically
honest.

A second useful lemma is an AB-scale equivalence:

```math
\log_2(\rho_{\min,\text{AB}}/D)
  =
  \log_2 M_{\text{cap}} + O(1)
```

along record near-critical rows.  The data suggest the difference is about
$0.47$ bits for the rows checked.  If this persists, correction-budget scale is
another expression of the AB/Haar frontier rather than a separate easy bound.

A third, harder, lemma would be an integer-affine obstruction:

```text
enough reciprocal load at candidate scale
  forces low local minima,
but the local affine/integrality/order system
  forces the integer realization scale high.
```

This is closest to a Hercher extension, but it is also the most proof-heavy.

### Immediate Work Order

1. Reanalyze saved witnesses with `scale_gap`, candidate scale, row/profile cap
   gaps, `Xi/R`, top correction share, and local-minimum context.
2. Add a word-only $\Xi_{\text{cycle}}(b)$ probe on high-floor / low-loss words.
3. Add scale-gap quantile tables to the correction-budget reports.
4. If those tables show a clean organizing effect, build a small
   scale-matching search objective:

```text
score = scale_gap_penalty + loss_penalty + row_penalty
```

   and use `Xi/R` only as an evaluation field.
5. Defer block compatibility graphs and denominator-scale studies until the
   word-only and scale-gap probes identify a smaller dangerous witness class.

## Log: Word-Only Correction Budget Check (2026-06-06)

The first proposed word-only test was:

```math
\Xi_{\text{cycle}}(b)
  =
  \sum_{j:\text{odd}}
  \log_2\!\left(1 + \frac{D}{3\rho_j(b)}\right)
```

and ask whether high-floor / low-loss words can have
$\Xi_{\text{cycle}}(b) < R(n,u)$.

This test is **not a filter**.  For positive-denominator words it is an
identity:

```math
\Xi_{\text{cycle}}(b) = R(n,u).
```

Reason: the rational cycle coordinates $x_j=\rho_j(b)/D$ satisfy the affine
cycle equation for the word.  Multiplying the odd-step factors around the
cycle gives

```math
1
  =
  \frac{3^u}{2^n}
  \prod_{j:\text{odd}}
  \left(1+\frac{1}{3x_j}\right),
```

so the logarithmic correction sum is exactly $n-u\log_2 3$.

Small checks confirmed this directly:

| row | words checked | `Xi_cycle/R` min | `Xi_cycle/R` max |
|---|---:|---:|---:|
| $(8,5)$ | $56$ | $1.000000000000$ | $1.000000000000$ |
| $(10,6)$ | $210$ | $1.000000000000$ | $1.000000000000$ |
| $(15,9)$ | $5005$ | $1.000000000000$ | $1.000000000000$ |
| $(27,17)$ | $20000$ sampled | $1.000000000000$ | $1.000000000000$ |

This is still useful: it rules out the naive algebraic pruning route.  The
word-only correction-budget object cannot be total $\Xi_{\text{cycle}}/R$.
The remaining word-only information is distributional:

```text
where is the forced reciprocal correction load carried?
```

Useful next word-only fields are:

1. top-1 and top-5 shares of $\Xi_{\text{cycle}}$;
2. candidate odd-min and local-min coordinates in bits;
3. location of the dominant correction terms relative to Haar root;
4. run/block context of the dominant correction terms;
5. whether high-floor AB-frontier words force concentrated low candidate
   minima, rather than diffuse reciprocal load.

This preserves the correction-budget thread, but changes its role:

```text
total candidate correction budget:
  tautological for a rational cycle word.

candidate correction distribution:
  possible structural constraint on high-floor words and affine/integrality.
```

## Log: Candidate Correction Distribution Pilot (2026-06-06)

Implemented the corrected distributional probe and added compact word labels to
active per-window panels.  New records store:

```text
word_int = fixed-width binary encoding of the parity word
```

with the row length needed to decode leading zeros.  This prevents another
lossy CSV batch: saved witnesses can now be reconstructed and re-scored in
$\rho$/candidate-coordinate space.

The new pilot:

```text
tools/probe_candidate_correction_distribution.py
  rows: (65,41), (149,94)
  scan: 38:96:5000
```

wrote:

```text
working_data/candidate_correction_distribution_65_149_5k_seed20260606.md
working_data/candidate_correction_distribution_65_149_5k_seed20260606.csv
```

### Pilot Results

For row $(65,41)$:

| cohort | count | scale-gap q50/q90/top | floor q50/q90/top | candidate top1 q50/q90/top | candidate top5 q50/q90/top |
|---|---:|---:|---:|---:|---:|
| all | $59$ | $56.4/70.7/80.3$ | $0.267/0.350/0.433$ | $0.126/0.215/0.233$ | $0.414/0.654/0.717$ |
| smallest gap $1\%$ | $1$ | $40.6/40.6/40.6$ | $0.144/0.144/0.144$ | $0.233/0.233/0.233$ | $0.650/0.650/0.650$ |
| floor $\ge 0.2$ | $36$ | $70.5/78.1/80.3$ | $0.337/0.352/0.433$ | $0.100/0.136/0.160$ | $0.393/0.439/0.613$ |

For row $(149,94)$ the sample was sparse:

| cohort | count | scale-gap q50/q90/top | floor q50/q90/top | candidate top1 q50/q90/top | candidate top5 q50/q90/top |
|---|---:|---:|---:|---:|---:|
| all | $8$ | $69.8/69.9/69.9$ | $0.233/0.235/0.235$ | $0.066/0.066/0.128$ | $0.239/0.241/0.362$ |
| smallest gap $1\%$ | $1$ | $67.0/67.0/67.0$ | $0.114/0.114/0.114$ | $0.128/0.128/0.128$ | $0.362/0.362/0.362$ |
| floor $\ge 0.2$ | $7$ | $69.8/69.9/69.9$ | $0.233/0.235/0.235$ | $0.063/0.066/0.066$ | $0.239/0.239/0.241$ |

Preliminary reading:

1. In this pilot, **smaller scale gap comes with worse floor and more
   concentrated candidate correction**.
2. High-floor windows have **larger scale gaps** and more diffuse candidate
   correction load.
3. No record in either row had scale gap $\le 32$ bits.  The gap obstruction is
   already visible at small sample size.
4. The dominant candidate correction index matched the Haar root in all top
   displayed records (`dominant_rel_haar_root = 0`).  This is potentially
   important: the candidate reciprocal load appears to be anchored exactly at
   the same root used by the Haar floor statistic.

This suggests the next falsifiable check:

```text
Is dominant candidate correction always, or almost always, located at the
minimum-rho / Haar root for high-floor supplied words?
```

If yes, correction distribution and Haar rooting are not orthogonal.  The
structure becomes:

```text
high floor:
  raises/diffuses candidate correction scale but increases actual scale gap.

small scale gap:
  forces concentrated candidate correction at the root but loses floor.
```

That is a cleaner candidate obstruction than total $\Xi_{\text{cycle}}$.

## Log: Symbolic Floor vs Candidate Correction Frontier (2026-06-06)

Extended `tools/probe_symbolic_floor_structure.py` with word-only candidate
correction distribution fields:

```text
candidate_top1_share
candidate_top5_share
dominant_rel_haar_root
```

The quick symbolic probe samples fixed-row words only; integer trajectories do
not enter.  This asks whether the floor/concentration tradeoff is already
present in word space.

Outputs:

```text
working_data/symbolic_floor_correction_frontier_65_2k_seed20260604.md
working_data/symbolic_floor_correction_frontier_149_2k_seed20260604.md
```

The larger 20k run was stopped because candidate $\rho$ scoring made it slower
than needed for a first check.  The 2k sample is enough for directional signal.

### Row $(65,41)$

| cohort | count | floor q50/q90/top | candidate top1 q50/q90/top | candidate top5 q50/q90/top |
|---|---:|---:|---:|---:|
| AB | $1$ | $1.000/1.000/1.000$ | $0.034/0.034/0.034$ | $0.162/0.162/0.162$ |
| all | $2000$ | $0.282/0.420/0.658$ | $0.119/0.189/0.306$ | $0.415/0.574/0.802$ |
| floor $\ge 0.2$ | $1657$ | $0.304/0.433/0.658$ | $0.110/0.150/0.167$ | $0.393/0.501/0.635$ |
| floor $\ge 0.35$ | $503$ | $0.403/0.502/0.658$ | $0.083/0.094/0.096$ | $0.320/0.361/0.400$ |
| loss $\le 2$ | $1251$ | $0.330/0.449/0.658$ | $0.101/0.126/0.134$ | $0.368/0.447/0.541$ |

### Row $(149,94)$

| cohort | count | floor q50/q90/top | candidate top1 q50/q90/top | candidate top5 q50/q90/top |
|---|---:|---:|---:|---:|
| AB | $1$ | $1.000/1.000/1.000$ | $0.015/0.015/0.015$ | $0.072/0.072/0.072$ |
| all | $2000$ | $0.148/0.243/0.458$ | $0.099/0.169/0.317$ | $0.348/0.528/0.824$ |
| floor $\ge 0.1$ | $1646$ | $0.163/0.251/0.458$ | $0.090/0.132/0.147$ | $0.321/0.438/0.585$ |
| floor $\ge 0.2$ | $468$ | $0.235/0.302/0.458$ | $0.062/0.071/0.073$ | $0.240/0.280/0.314$ |
| floor $\ge 0.35$ | $16$ | $0.384/0.410/0.458$ | $0.038/0.041/0.042$ | $0.166/0.185/0.192$ |

### Reading

The tradeoff is already visible symbolically:

```text
higher Haar floor / lower loss
  => more diffuse candidate correction load
  => smaller candidate top1/top5 shares.
```

This is consistent with the integer pilot:

```text
integer high-floor windows:
  large scale gap + diffuse candidate correction

integer smallest-gap windows:
  lower floor + more concentrated candidate correction
```

The `dominant_rel_haar_root = 0` signal also appears throughout the symbolic
sample.  This should probably be treated as an algebraic alignment, not a
surprising empirical effect.  The dominant correction term is the smallest
candidate coordinate, i.e. the minimum $\rho_j/D$ boundary, and the Haar floor
root is the same minimum-coordinate root under the floor-ratio identification.

So the active structural statement becomes:

```text
high floor diffuses the forced rational correction load;
concentrated correction requires leaving the high-floor frontier;
integer supply of high-floor words occurs far above candidate scale.
```

This suggests a two-layer target:

1. Prove or model the symbolic frontier:

```text
floor_ratio >= theta
  => candidate_top1_share <= F_1(theta, n, u)
  => candidate_top5_share <= F_5(theta, n, u).
```

2. Overlay integer supply:

```text
within the high-floor/diffuse-correction symbolic class,
actual supplied scale_gap is large.
```

The first layer looks algebraic/combinatorial and tractable.  The second layer
is still the hard integer-tree supply component.

## Log: Top-1 Floor/Correction Product Lemma Candidate (2026-06-06)

The best-case hypothesis from the symbolic frontier was:

```text
high floor should force low candidate correction concentration.
```

An exact small-row probe found a sharper algebraic form for the top correction
term.  For row $(n,u)$ with positive denominator $D=2^n-3^u$, let
$\rho_{\min}(b)=\min_j \rho_j(b)$ and let $b_{\text{AB}}$ be the AB frontier
word.  The floor ratio is

```math
\operatorname{floor}(b)
  =
  \frac{\rho_{\min}(b)}{\rho_{\min}(b_{\text{AB}})}.
```

The largest candidate correction term is at $\rho_{\min}(b)$:

```math
\operatorname{top1}(b)
  =
  \frac{
    \log_2\!\left(1+\frac{D}{3\rho_{\min}(b)}\right)
  }{
    R(n,u)
  }.
```

Therefore:

```math
\operatorname{floor}(b)\operatorname{top1}(b)
  =
  \frac{
    \rho_{\min}(b)
    \log_2\!\left(1+\frac{D}{3\rho_{\min}(b)}\right)
  }{
    \rho_{\min}(b_{\text{AB}})R(n,u)
  }.
```

For $c>0$, the function

```math
x\log(1+c/x)
```

is increasing in $x>0$, because

```math
\frac{d}{dx}\left[x\log(1+c/x)\right]
  =
  \log(1+c/x)-\frac{c}{x+c}
  > 0.
```

Since AB maximizes $\rho_{\min}$ in these tested rows, this gives the candidate
lemma:

```math
\operatorname{floor}(b)\operatorname{top1}(b)
  \le
  \operatorname{top1}(b_{\text{AB}}).
```

Equivalently, for any floor threshold $\theta>0$:

```math
\operatorname{floor}(b)\ge\theta
  \quad\Longrightarrow\quad
  \operatorname{top1}(b)
  \le
  \frac{\operatorname{top1}(b_{\text{AB}})}{\theta}.
```

This is exactly the kind of simple symbolic structure we were hoping to find.
It does not yet control top-5, entropy, or integer supply scale gap, but it
does explain why high-floor symbolic words cannot carry a large single
candidate correction spike.

Exact small-row checks:

| row | words | AB top1 | max floor*top1 |
|---|---:|---:|---:|
| $(8,5)$ | $56$ | $0.25890$ | $0.25890$ |
| $(10,6)$ | $210$ | $0.20588$ | $0.20588$ |
| $(15,9)$ | $5005$ | $0.13726$ | $0.13726$ |
| $(18,11)$ | $31824$ | $0.12170$ | $0.12170$ |
| $(20,12)$ | $125970$ | $0.10294$ | $0.10294$ |

The extremizer for top-1 product is the AB word in these checks.

### Caveats

1. This relies on the AB word maximizing $\rho_{\min}$ for the row.  That is
   supported by current AB/frontier work but should be stated as an input or
   proved separately for the row class.
2. Top-1 control is not enough for cycle obstruction.  A hypothetical word
   could distribute correction across several low candidate coordinates.
3. The top-5 product is close to AB in these checks but not exactly always
   maximized by AB; row $(18,11)$ had a nearby non-AB top-5 product slightly
   above AB.  Multi-term correction concentration needs a separate majorization
   or low-coordinate counting statement.

### Next Algebraic Target

Try to extend top-1 control to a counting/majorization statement:

```text
high floor
  => not too many rho_j can lie close to rho_min
  => top-k candidate correction share is bounded.
```

The natural object is the low-coordinate counting function:

```math
N_b(\lambda)
  =
  \#\{j:\rho_j(b)\le \lambda\rho_{\min}(b)\}.
```

If high-floor AB-like words force $N_b(\lambda)$ to grow slowly for small
$\lambda$, then top-k and entropy bounds may follow from the top-1 mechanism.

## Log: Low-Coordinate Count Probe (2026-06-06)

Added `low_candidate_coordinate_count(word, factor)` and extended
`tools/probe_symbolic_floor_structure.py` with:

```text
N1.1 = #{j: rho_j <= 1.1 rho_min}
N1.5 = #{j: rho_j <= 1.5 rho_min}
N2   = #{j: rho_j <= 2.0 rho_min}
```

The agnostic side review independently recommended this same direction:
low-coordinate counting or majorization is the natural extension of the top-1
product lemma, because top-1 alone cannot control distributed correction.

### Exact Small-Row Check

For rows $(8,5)$, $(10,6)$, $(15,9)$, and $(20,12)$, the AB word matched the
maximum observed low-coordinate count for all tested
$\lambda\in\{1,1.1,1.25,1.5,2,2.5,3,4,5,8,10\}$.

Row $(18,11)$ exposed an important caveat:

```text
lambda = 1.1:
  AB count = 2
  exact max = 3
```

So the overstrong claim

```text
N_b(lambda) <= N_AB(lambda) for every lambda
```

is false in this row.  However, AB still matched the maximum for
$\lambda=1,1.25,1.5,2,2.5,3,4,5,8,10$, and the top-k product violations were
small:

| row | k | max floor*top-k | AB top-k |
|---|---:|---:|---:|
| $(18,11)$ | $2$ | $0.24064$ | $0.23664$ |
| $(18,11)$ | $3$ | $0.34949$ | $0.34446$ |
| $(18,11)$ | $5$ | $0.54116$ | $0.54016$ |

This suggests that exact AB majorization is too rigid, but an approximate or
thresholded low-tail bound may still be natural.

### Sampled Larger Rows

In 5000 random symbolic samples for $(27,17)$, $(46,29)$, and $(65,41)$, no
sample exceeded the AB low-coordinate counts for the tested $\lambda$ values.
Samples were generally far below AB at moderate $\lambda$, especially for
larger rows.

### Updated Symbolic Reports

The compact reports with low-count fields are:

```text
working_data/symbolic_floor_low_counts_65_1k_seed20260604.md
working_data/symbolic_floor_low_counts_149_1k_seed20260604.md
```

For $(65,41)$:

| cohort | count | floor q50/q90/top | top1 q50/q90/top | top5 q50/q90/top | N1.1 q50/q90/top | N1.5 q50/q90/top | N2 q50/q90/top |
|---|---:|---:|---:|---:|---:|---:|---:|
| AB | $1$ | $1.000/1.000/1.000$ | $0.034/0.034/0.034$ | $0.162/0.162/0.162$ | $6/6/6$ | $24/24/24$ | $41/41/41$ |
| all | $1000$ | $0.279/0.419/0.651$ | $0.120/0.190/0.306$ | $0.419/0.576/0.802$ | $1/1/3$ | $2/4/10$ | $5/9/19$ |
| floor $\ge 0.35$ | $237$ | $0.402/0.502/0.651$ | $0.083/0.093/0.096$ | $0.318/0.359/0.397$ | $1/2/3$ | $3/5/10$ | $8/12/19$ |
| floor $\ge 0.5$ | $26$ | $0.534/0.593/0.651$ | $0.062/0.066/0.067$ | $0.263/0.282/0.291$ | $1/3/3$ | $5/7/10$ | $13/16/19$ |

For $(149,94)$:

| cohort | count | floor q50/q90/top | top1 q50/q90/top | top5 q50/q90/top | N1.1 q50/q90/top | N1.5 q50/q90/top | N2 q50/q90/top |
|---|---:|---:|---:|---:|---:|---:|---:|
| AB | $1$ | $1.000/1.000/1.000$ | $0.015/0.015/0.015$ | $0.072/0.072/0.072$ | $13/13/13$ | $55/55/55$ | $95/95/95$ |
| all | $1000$ | $0.148/0.247/0.458$ | $0.099/0.167/0.317$ | $0.345/0.524/0.824$ | $1/2/4$ | $2/4/9$ | $5/10/20$ |
| floor $\ge 0.2$ | $241$ | $0.238/0.310/0.458$ | $0.062/0.071/0.073$ | $0.236/0.279/0.312$ | $1/2/4$ | $3/6/9$ | $9/13/20$ |
| floor $\ge 0.35$ | $11$ | $0.389/0.410/0.458$ | $0.038/0.041/0.042$ | $0.166/0.174/0.176$ | $1/2/3$ | $8/8/9$ | $18/20/20$ |

### Interpretation

The higher-floor symbolic cohorts have:

```text
lower top1/top5 correction concentration,
but more low-coordinate support than generic words.
```

That is the expected diffusion mechanism: high floor does not eliminate low
candidate coordinates; it spreads them into a broader low tail.  This explains
why top-1 is easy but top-k needs low-tail counting or majorization.

The updated candidate proof target is therefore not exact AB domination at all
$\lambda$, but a softer statement:

```text
high floor forces the candidate correction load to spread across many
near-minimum coordinates, bounding any fixed top-k share.
```

The useful algebra may be a Lorenz/majorization curve for the normalized
candidate coordinate profile:

```math
\left(\rho_{(1)}/\rho_{\min},\rho_{(2)}/\rho_{\min},\ldots\right).
```

This remains separate from, but compatible with, the integer-supply scale-gap
obstruction.

## Log: Candidate Correction Lorenz Frontier Probe (2026-06-06)

Added `candidate_cycle_correction_shares`,
`candidate_cycle_lorenz_prefixes`, and `candidate_cycle_effective_support`.
The Lorenz prefixes are:

```math
L_k(b)=\sum_{i=1}^k p_{(i)}(b),
```

where $p_{(i)}$ are candidate correction shares sorted decreasingly.  The new
probe `tools/probe_candidate_lorenz_frontier.py` reports, by floor threshold,
both:

```text
max L_k
max floor_ratio * L_k
```

with witness word labels.

Outputs:

```text
working_data/candidate_lorenz_frontier_15_9_exact.md
working_data/candidate_lorenz_frontier_18_11_exact.md
working_data/candidate_lorenz_frontier_20_12_exact.md
working_data/candidate_lorenz_frontier_65_41_sample3k.md
```

### Exact Rows

Rows $(15,9)$ and $(20,12)$ show exact AB floor-weighted Lorenz extremality for
all tested $k\in\{1,2,3,5,8,13\}$:

```text
max_b floor(b) * L_k(b) = L_k(AB).
```

For $(15,9)$:

| k | max floor*L_k | AB L_k |
|---:|---:|---:|
| 1 | $0.137255$ | $0.137255$ |
| 2 | $0.274510$ | $0.274510$ |
| 3 | $0.411766$ | $0.411766$ |
| 5 | $0.631035$ | $0.631035$ |
| 8 | $0.913557$ | $0.913557$ |

For $(20,12)$:

| k | max floor*L_k | AB L_k |
|---:|---:|---:|
| 1 | $0.102941$ | $0.102941$ |
| 2 | $0.205883$ | $0.205883$ |
| 3 | $0.308824$ | $0.308824$ |
| 5 | $0.493992$ | $0.493992$ |
| 8 | $0.740670$ | $0.740670$ |

Row $(18,11)$ is the important caveat.  It has exact top-1 agreement, but
small floor-weighted overshoots for multi-term prefixes:

| k | max floor*L_k | AB L_k | overshoot |
|---:|---:|---:|---:|
| 1 | $0.121705$ | $0.121705$ | $0$ |
| 2 | $0.240643$ | $0.236638$ | $0.004005$ |
| 3 | $0.349490$ | $0.344460$ | $0.005030$ |
| 5 | $0.541159$ | $0.540164$ | $0.000995$ |

Thus the cleanest exact conjecture is false as stated for all rows:

```text
floor(b) * L_k(b) <= L_k(AB)
```

but it is very close in the tested counter-row.

### Sampled Row $(65,41)$

In a 3000-word sample, the same floor-weighted Lorenz quantities sit near the
AB values:

| k | sampled max floor*L_k | AB L_k |
|---:|---:|---:|
| 1 | $0.033526$ | $0.033528$ |
| 2 | $0.066523$ | $0.066493$ |
| 3 | $0.098857$ | $0.098906$ |
| 5 | $0.159362$ | $0.162113$ |
| 8 | $0.237254$ | $0.253003$ |
| 13 | $0.354502$ | $0.394604$ |

The $k=2$ sampled overshoot is tiny; larger prefixes are below AB in this
sample.

### Current Best Hypothesis

The top-1 lemma is probably exact.  For Lorenz prefixes, the better target is
an approximate or row-dependent envelope:

```text
floor(b) * L_k(b)
  <= L_k(AB) + epsilon_k(n,u),
```

where $\epsilon_k$ may be zero on some rows and small on others.  A stronger
version may hold after replacing AB by the true row extremal Lorenz envelope:

```text
E_k(n,u)=max_b floor(b) * L_k(b).
```

This is still useful because it turns the qualitative statement

```text
high floor diffuses correction
```

into a computable symbolic frontier:

```text
floor(b) >= theta
  => L_k(b) <= E_k(n,u) / theta.
```

The next algebraic question is whether $E_k(n,u)$ has a simple AB/Christoffel
description, or at least a row-asymptotic bound strong enough to combine with
integer scale-gap data.

## Log: Lorenz Driver Fields (2026-06-06)

Extended `tools/probe_candidate_lorenz_frontier.py` so each extremal witness
also reports:

```text
effective support
cyclic Hamming distance to AB
(local minima, max one-run, max zero-run)
(N1.1, N1.5, N2)
```

Outputs:

```text
working_data/candidate_lorenz_frontier_18_11_exact_drivers.md
working_data/candidate_lorenz_frontier_65_41_sample3k_drivers.md
```

### What The Driver Fields Suggest

For row $(18,11)$, the raw `max L_k` records are very concentrated but poor
floor words:

```text
floor about 0.30
Hamming distance to AB about 8
runs like (m=1, max one-run=11, max zero-run=7)
low counts like (1,1,3)
effective support about 4.3
```

These are not dangerous high-floor words.  They are the expected concentrated,
low-floor extreme.

The floor-weighted overshoot records are more structured.  Examples:

```text
k=2 product word:
  floor=0.6765
  Hamming distance to AB=2
  runs=(5,5,3)
  low counts=(2,3,6)
  effective support=8.16

k=3 product word:
  floor=0.8642
  Hamming distance to AB=2
  runs=(5,5,3)
  low counts=(3,5,9)
  effective support=9.46

k=5 product word:
  floor=0.9598
  Hamming distance to AB=2
  runs=(6,3,2)
  low counts=(2,6,11)
  effective support=10.29
```

AB for the same row has:

```text
floor=1
Hamming distance=0
runs=(7,2,1)
low counts=(2,7,12)
effective support=10.58
```

So the overshoots are not arbitrary.  They look like near-AB words with one or
two local rearrangements that trade a small amount of floor for a slightly more
front-loaded correction profile.

For sampled row $(65,41)$, product witnesses are farther from AB in Hamming
distance, but they show the same broad split:

```text
raw max L_k:
  low floor, long runs, very low effective support

floor-weighted product witnesses:
  higher floor, much larger effective support, broader low-coordinate counts
```

### Missing Statistic Candidate

The likely missing word statistic is not plain Hamming distance alone.  It is a
**local rearrangement distance from the AB low-tail profile**:

```text
how many low-rho coordinates are shifted earlier/later relative to AB?
```

Equivalent computational candidates:

1. Low-count deficit/excess vector:

```math
\Delta_\lambda(b)=N_b(\lambda)-N_{\text{AB}}(\lambda)
```

for a small grid of $\lambda$.

2. Lorenz product residual:

```math
\operatorname{res}_k(b)
  =
  \operatorname{floor}(b)L_k(b)-L_k(AB).
```

3. Near-AB move class: cyclic Hamming distance plus run-profile delta from AB,
   especially changes in `(m, max one-run, max zero-run)`.

4. Local low-tail displacement: compare the positions of the first $k$ lowest
   $\rho_j$ values, rooted at the minimum, against AB.

The next targeted probe should classify frontier witnesses by these fields,
not just report maxima.  In particular, for each row and k:

```text
top positive residual witnesses
top negative residual high-floor witnesses
AB neighbor words at Hamming distance <= 2 or <= 4
```

This may reveal whether the $(18,11)$ overshoot is a small finite-row
deformation of AB or a recurring family.

## Candidate Lorenz Residual Classifier

The next probe now records explicit Lorenz residual witnesses:

```math
\operatorname{res}_k(b)
  =
  \operatorname{floor}(b)L_k(b)-L_k(AB).
```

For each checked $k$, the report lists the largest positive residuals and the
most negative high-floor residuals, together with:

```text
cyclic word integer
floor
L_k
effective support
cyclic Hamming distance to AB
run profile and run delta from AB
low-coordinate counts and deltas
positions of the lowest rho coordinates, rooted at the minimum
```

Outputs:

```text
working_data/candidate_lorenz_residuals_18_11_exact.md
working_data/candidate_lorenz_residuals_20_12_exact.md
working_data/candidate_lorenz_residuals_65_41_sample3k.md
```

### Exact Row $(18,11)$

The known top-$k$ product overshoots are real but highly structured.  For
$k=2,3,5$, the largest positive residual witnesses are all cyclic Hamming
distance $2$ from AB, and the top rows are rotations of the same local pattern.

Representative residuals:

| $k$ | top residual | floor | $L_k$ | AB ham | runs | run delta | low-count delta |
|---:|---:|---:|---:|---:|---|---|---|
| $2$ | $0.004005$ | $0.676527$ | $0.355703$ | $2$ | $(5,5,3)$ | $(-2,3,2)$ | $(0,-4,-6)$ |
| $3$ | $0.005030$ | $0.864242$ | $0.404389$ | $2$ | $(5,5,3)$ | $(-2,3,2)$ | $(1,-2,-3)$ |
| $5$ | $0.000996$ | $0.959775$ | $0.563840$ | $2$ | $(6,3,2)$ | $(-1,1,1)$ | $(0,-1,-1)$ |

This looks like a local rearrangement exception, not broad failure of the AB
envelope.

### Exact Row $(20,12)$

The same check on $(20,12)$ shows no positive residual witnesses for
$k=2,3,5$ after numerical tolerance.  AB itself is the product maximizer in the
exact enumeration.

The strongest high-floor negative residuals remain close to AB in floor but
lose substantially in low-coordinate supply:

```text
k=2 high-floor negatives:
  floor about 0.786
  AB Hamming distance 4
  low-count delta (-3,-4,-7)

k=5 high-floor negatives:
  floor about 0.753
  AB Hamming distance 6
  low-count delta (-3,-5,-8)
```

This supports the interpretation that the low-coordinate count profile is a
real driver of the product envelope.

### Sampled Row $(65,41)$

In a 3000-word sample, the only positive residuals were for $k=2$, and they
were tiny:

```text
top k=2 residual about 2.9e-5
second k=2 residual about 7.0e-6
k=3 and k=5: no positive residuals in the sample
```

The positive sampled words are not near AB in cyclic Hamming distance, but the
sample is too sparse to interpret as a frontier classification.  The useful
read is weaker: at larger row, broad random sampling did not find meaningful
top-$k$ product overshoots beyond a negligible $k=2$ leakage.

### Current Hypothesis

The practical hypothesis is now:

```text
AB is the exact or asymptotic extremizer for floor-weighted Lorenz prefixes,
except for small-row/local-neighbor rearrangements.
```

A proof route, if one exists, should probably classify local AB perturbations
first.  The next algebraic target is a Hamming-neighborhood delta formula:

```text
take AB, apply a small cyclic local swap/rearrangement,
compute the exact changes in
  floor,
  the first k candidate-correction shares,
  low-rho coordinate positions,
  low-count vector.
```

If every allowed local perturbation loses product after a row threshold, then
the remaining task becomes controlling words far from AB, likely through a
coarser low-count or majorization bound.

## AB Lorenz Neighborhood Probe

The next small-scale refinement was to stop searching broad symbolic space and
look directly inside short Hamming shells around the AB word.

Tool:

```text
tools/probe_ab_lorenz_neighborhood.py
```

For each row, the probe generates weight-preserving Hamming neighbors of the AB
word at distances $0,2,4$, scores $\operatorname{floor}(b)L_k(b)-L_k(AB)$, and
records the local move signature:

```text
positions where AB 1 becomes 0
positions where AB 0 becomes 1
local bit context around each changed position
run delta
low-count delta
low-rho positions
```

Outputs:

```text
working_data/ab_lorenz_neighborhood_18_20_22_24_d0_2_4.md
working_data/ab_lorenz_neighborhood_18_20_22_24_d0_2_4.csv
working_data/ab_lorenz_neighborhood_26_28_30_d0_2_4.md
working_data/ab_lorenz_neighborhood_26_28_30_d0_2_4.csv
working_data/ab_lorenz_neighborhood_32_36_d0_2_4.md
working_data/ab_lorenz_neighborhood_32_36_d0_2_4.csv
```

### Small-Shell Summary

The simple threshold hypothesis is false at this scale.  AB is not uniformly
the floor-weighted Lorenz extremizer in Hamming shells $2$ and $4$ once we move
past $(20,12)$.  Positive residuals recur, but in a very structured way.

Representative maximum residuals:

| row | AB blocks $(A,B)$ | active $k$ | top residual |
|---:|---:|---|---:|
| $(18,11)$ | $(3,4)$ | $2,3,5$ | $0.005030$ |
| $(20,12)$ | $(4,4)$ | none | $0$ |
| $(22,13)$ | $(5,4)$ | $2,3,5$ | $0.007451$ |
| $(24,15)$ | $(3,6)$ | none | $0$ |
| $(26,16)$ | $(4,6)$ | $3,5$ | $0.000608$ |
| $(28,17)$ | $(5,6)$ | $2,3,5,8$ | $0.010129$ |
| $(30,18)$ | $(6,6)$ | none | $0$ |
| $(32,19)$ | $(7,6)$ | $2,3,5,8$ | $0.008274$ |
| $(32,20)$ | $(4,8)$ | none | $0$ |
| $(34,21)$ | $(5,8)$ | $2,3,5,8$ | $0.006140$ |
| $(36,22)$ | $(6,8)$ | $3,5,8$ | $0.003143$ |

The zero rows are useful.  They include balanced AB-block cases $(4,4)$ and
$(6,6)$, but also the unbalanced rows $(3,6)$ and $(4,8)$.  So the driver is
not merely $A=B$ or row size.

### Recurrent Move Classes

The top positive witnesses repeatedly move mass out of local AB contexts like:

```text
1->0 at 10101 or 01101 contexts
0->1 at 11010, 11011, 01011, or 01010 contexts
```

Common residual-winning deltas include:

```text
run delta      (-2, 3, 2), (-3, 3, 2), (-2, 2, 2), (-2, 1, 1)
low-count delta (1,-2,-4), (1,-3,-6), (2,-4,-6), (0,-2,-2)
```

This is a better target than raw Hamming distance.  The obstruction is a local
AB/Christoffel rearrangement: it can increase the first few correction shares
enough to beat the floor loss for selected $k$, even when it remains very close
to AB.

### Updated Hypothesis

The current working hypothesis is:

```text
AB is not a literal local maximizer of floor(b) L_k(b).
Instead, positive residuals are produced by a small family of local
AB-neighborhood rearrangements.  These rearrangements are algebraically
classifiable and may have bounded total effect.
```

This points away from an immediate large random overnight search.  The next
high-value step is an algebraic move-class model:

```text
1. classify one-swap and two-swap local contexts around AB;
2. derive exact or asymptotic changes in floor and the first k correction
   shares for each context;
3. separate harmless rows/classes from residual-positive classes;
4. ask whether positive classes are still globally controllable by low-count
   or majorization bounds.
```

For larger computation, the right overnight test is not broad random sampling
yet.  It should be a move-class panel over many AB rows, with progress output
and CSV partials, tracking the maximum residual by local signature.

## Weighted Coordinates For AB Neighborhood Moves

The earlier weighted-defect work in `../surveys/near-neutral-trajectories.md` applies
directly here.  Plain Hamming distance, raw run defects, and centered range are
not the right coordinates because the AB floor is a rooted exponential
functional.  The current AB-neighborhood probe now records the older
weighted-recovery fields:

```text
weighted_loss_bits
AB-prefix deficiency depth and area
AB T(0.10) recovery time
early rooted contribution share through 8 steps
```

It also records a first direct rooted transport score:

```text
transport_balance = direct AB-rooted one-potential gained at 0->1 sites
                    - direct AB-rooted one-potential lost at 1->0 sites
```

Output:

```text
working_data/ab_lorenz_neighborhood_weighted_positive_panel.md
working_data/ab_lorenz_neighborhood_weighted_positive_panel.csv
```

### What Separates

On the positive-row panel $(18,11)$, $(22,13)$, $(28,17)$, $(32,19)$:

| cohort | count | max residual | weighted loss q50/max | deficit area q50/max | early-8 q50/max |
|---|---:|---:|---:|---:|---:|
| positive residual | $2880$ | $0.010129$ | $0.238/0.701$ | $0.064/0.211$ | $0.235/0.837$ |
| nonpositive | $98772$ | $\approx 0$ | $0.861/2.502$ | $0.172/0.319$ | $0.326/0.901$ |

So positive residual words are low-loss, low-deficit AB-neighborhood survivors.
They are not the expensive delayed-recovery defects from the earlier Program A
work.  They preserve most of the AB floor and improve the first few
candidate-correction shares.

The simple direct transport score is not sufficient by itself.  Many top
positive witnesses still have negative direct transport balance.  That means
the residual gain is not just "move a one to a larger direct AB-rooted
potential."  The nonlinear effect is in how the move changes subsequent prefix
products, rerooted low-$\rho$ positions, and the top few correction shares.

### Current Missing Object

The missing invariant is closer to a **rooted exponential transport profile**
than weighted Hamming:

```text
for each AB-local move:
  identify the cyclic arc whose prefix products change;
  weight that arc relative to the active low-rho / minimum-weight root;
  measure whether the move creates additional early low-rho coordinates;
  charge the resulting floor loss separately from the Lorenz-prefix gain.
```

The next small algebraic step should derive the exact one-swap update to
rooted prefix products and candidate-correction shares.  The direct transport
score is only the zeroth-order coordinate; the first-order arc update is the
thing we appear to be missing.

## Compact Arc-Profile Test

To keep the $\rho$ data from expanding again into a full coordinate problem,
the AB-neighborhood probe now also records a compact local-global summary:

```text
prefix_delta_min / prefix_delta_max
boost_steps and delay_steps
boost_area, delay_area, absolute arc area, signed arc area
rankwise low-rho displacement from AB
```

Here the rooted prefix delta is:

```text
ones(perturbed rooted prefix) - ones(AB rooted prefix).
```

Negative levels are reciprocal-prefix boosts because the perturbed word has a
smaller prefix product than AB on that arc.  Positive levels are delayed or
heavier arcs.

Output:

```text
working_data/ab_lorenz_neighborhood_compact_arc_panel.md
working_data/ab_lorenz_neighborhood_compact_arc_panel.csv
```

### Compression Check

On the same positive-row panel, there were $2880$ positive residual records.
Grouping them by different proposed compact signatures gave:

| grouping | group count | largest group sizes |
|---|---:|---|
| $k$ + run delta + low-count delta | $741$ | $26,26,25,23,\ldots$ |
| $k$ + arc profile | $291$ | $92,76,73,65,\ldots$ |
| $k$ + arc profile + run + low-count | $1961$ | $9,9,8,8,\ldots$ |
| $k$ + boost/delay area + low-count | $1234$ | $23,23,22,16,\ldots$ |
| $k$ + low-rho displacement | $85$ | $708,441,367,251,\ldots$ |

This is a clarifying negative result.  The local arc profile is meaningful, but
it does not by itself compress the residual-positive family enough.  Adding
more local fields quickly fragments the data.

The strongest compression came from low-rho displacement.  That says the global
piece is not optional: these moves are local AB rearrangements, but what matters
most is how the move repositions the first few low-$\rho$ coordinates.

### Updated Local-Global Read

The compact model should therefore be:

```text
residual-positive move
  = low-loss AB-neighborhood survivor
  + favorable low-rho displacement pattern
  + local arc profile explaining how the displacement is created.
```

The local arc profile may be the proof mechanism, but the observed classifier
is still global.  A proof path cannot just enumerate local contexts; it has to
show how those contexts can or cannot move the first few low-$\rho$ ranks.

This keeps the problem smaller than full $\rho$ tracking, but it also tells us
where the hard part lives:

```text
usable target:
  derive a one-swap/two-swap formula for low-rho rank displacement,
  then bound Lorenz gain from that displacement plus floor loss.

not enough:
  Hamming distance,
  direct transport balance,
  local arc profile alone.
```

## Status Of Review Options After AB-Neighborhood Weighting

The independent-review options are still tracked and mostly still live.  The
AB-neighborhood weighting pass narrows their role rather than replacing them.

Current status:

1. **Same-cylinder integer bias** remains live and is now the most relevant
   integer-supply channel.  Earlier same-cylinder probes already showed that
   actual integer completions inside some named rooted cylinders differ from
   uniform symbolic completions.  The new AB-neighborhood result says the next
   version should score low-$\rho$ displacement and floor-weighted Lorenz
   residuals, not only floor/loss.
2. **Root-placement DP** remains live.  The compact arc result makes this more
   attractive: local moves matter only through the rooted low-$\rho$ ranks, so
   a DP over rooted bridge/minimum conditions may be the right symbolic
   baseline.
3. **Conditioned Haar-cascade tails** remain live.  This is the clean symbolic
   replacement for a naive Lemma-D bound: estimate low-loss and low-coordinate
   displacement tails conditioned on rooted cylinders.
4. **Broad non-concentration / negative theorem** remains a fallback, not the
   next active path.  If same-cylinder bias and conditioned tails fail to
   produce a compressible mechanism, the useful theorem may be that integer
   supply does not feed the symbolic high-floor frontier strongly enough.
5. **Correction-budget / scale-gap options** are a parallel cycle-facing layer.
   They are not obsolete, but they answer a different question: whether a
   high-floor word realized at an actual integer scale can supply enough
   additive correction for cycle closure.  They should be combined with the
   cylinder channel after the word-supply mechanism is better characterized.

The practical replacement for Lemma D is therefore not a single local weighted
move lemma.  It is the combined channel:

```text
rooted cylinder / integer-tree measure
  + conditioned Haar low-loss tail
  + low-rho displacement control
  + later scale-gap / correction-budget filter.
```

Immediate next experiment:

```text
same-cylinder integer-vs-symbolic comparison
  with added low-rho displacement, AB-neighborhood residual,
  compact arc profile, and weighted-loss fields.
```

## Log: Finite-Window Visibility Measure Reframe (2026-06-06)

The latest synthesis exposed a missing intermediate law between symbolic
fixed-row sampling and actual forward integer-window scans.  The current
cylinder program has been comparing:

```text
uniform fixed-row symbolic words
  vs
actual forward trajectory windows.
```

But actual windows are not just parity-cylinder realizations.  They are parity
cylinders filtered by a finite observation rule: seed range, stopping floor,
sliding-window multiplicity, and the requirement that the whole observed window
remain visible above the floor.  This can create a real tilt before any deeper
integer-tree law is invoked.

For a fixed word `$b$` of length `$n$`, the parity cylinder is

```text
x == r_b mod 2^n.
```

Every prefix has an affine form

```math
x_j=\frac{3^{u_j}x+c_j}{2^j}.
```

Therefore the visibility condition `$x_j \ge F$` for all prefixes reduces to a
single lower bound on `$x$`:

```math
x \ge \max_j
\left\lceil
\frac{F2^j-c_j}{3^{u_j}}
\right\rceil.
```

Thus, for a chosen start interval `[X_0,X_1)` and floor `$F$`, the exact
finite-window visibility count is just:

```text
#{x in [X_0,X_1): x == r_b mod 2^n and all prefixes stay above F}.
```

This gives a new null model:

```text
uniform fixed-row symbolic law
  -> exact finite-window visibility law
  -> actual forward trajectory-window law
  -> cycle admissibility at candidate scale rho/D.
```

The payoff is diagnostic.  If finite-window visibility predicts the
same-cylinder integer bias, then the mysterious "integer-tree measure" becomes
an interval-counting / transfer-operator problem.  If visibility does not
predict it, the residual lift is genuine long-memory trajectory structure and
should be modeled separately.

Tool started:

```text
tools/probe_window_visibility_measure.py
```

The first version scores fixed-row words by exact visible-start count over a
chosen bit interval and floor, then reports visibility, floor, and weighted
loss cohorts.  It deliberately does not yet model sliding-window multiplicity
or incoming seed supply; those should be later layers, not assumptions baked
into the first null model.

Immediate next comparisons:

1. Run exact small rows and sampled larger rows to see whether visibility alone
   correlates with low loss, high floor, or low-rho displacement.
2. Add rooted-cylinder conditioning: compare uniform symbolic completions
   inside a named cylinder against visibility-weighted completions inside the
   same cylinder.
3. Compare visibility-weighted cylinder lifts with actual forward-scan lifts.
   The residual after this correction is the real integer-tree signal.
4. If the visibility law explains much of the lift, promote it to a
   finite-state / transfer-operator model over rooted cylinders and prefix
   affine thresholds.

### First visibility smoke runs

Two first reports were generated:

```text
working_data/window_visibility_20_12_exact_seed20260606.md
working_data/window_visibility_65_41_sample3k_seed20260606.md
```

The immediate lesson is that raw visible-start count is not a stable scalar by
itself.  For row `(20,12)` with start bits `12:28` and floor bits `12`, all
`125970` exact fixed-row words are visible and each has `256` visible starts,
so the count saturates.  For row `(65,41)` with sampled words, start bits
`20:60`, and floor bits `12`, only `75/3000` sampled words are visible because
the start interval is shorter than the modulus `2^65`, so the count is mostly
residue-position dominated.

The more stable first statistic is the visibility lower-bound scale:

```text
L_F(b)=max_j ceil((F 2^j - c_j)/3^u_j).
```

Small lower-bound cohorts show the expected tilt toward better placement.  In
the exact `(20,12)` run, the smallest-lower-bound `1%` has floor
`0.7/0.8213/1` and loss `0.515/0.7805/0.8932`, while the top raw-visibility
`1%` is uninformative because visibility has saturated.  In the sampled
`(65,41)` run, the smallest-lower-bound `1%` has lower-bound bits pinned near
`12.02` and floor `0.3557/0.4706/0.5089`, again separating a threshold-scale
effect from raw residue count.

So the next probe should not ask "which words have the most visible starts?"
without matching the interval to the modulus.  It should ask whether
`L_F(b)`, or a rooted-cylinder version of it, predicts the same-cylinder
integer lift after controlling for floor and weighted loss.

## Log: Same-Cylinder Visibility Bias Probe (2026-06-06)

Tool:

```text
tools/probe_cylinder_visibility_bias.py
```

Reports:

```text
working_data/cylinder_visibility_bias_317_184_floor12_30k_sym2k_seed202606062.md
working_data/cylinder_visibility_bias_317_190_floor12_50k_sym2k_seed202606063.md
```

Important run convention: the integer scans need the fixed floor
`--stop-floor-bits 12`.  Without it, `accelerated_integer_excursion` stops as
soon as the trajectory drops below the seed, so seed-scale random samples often
produce only a short return-below-seed prefix and no length-317 eligible
windows.  The fixed-floor convention matches the earlier positive
same-cylinder reports.

This probe compares actual integer windows matching a named Haar-rooted
cylinder against symbolic completions that canonicalize to the same cylinder.
For each oriented word it computes:

```text
lower-bound bits = log2 L_F(b)
entry bits       = log2 first x >= L_F(b) with x == r_b mod 2^n
interval count   = # visible starts in [2^38,2^96)
```

It also adds an offset-matched symbolic orientation: for each symbolic rooted
completion, choose a Haar-root offset from the integer records in the same
cylinder and rotate the symbolic word so the root sits at the same observed
offset distribution.

The result is much stronger than the raw lower-bound smoke test.  The
integer-supplied words are not merely low-$L_F$; their one-sided parity
cylinder entry is already at seed scale, and the report verifies
`entry=actual` for the integer records.

Representative entry-bit medians:

| row/spec | integer observed entry q50/q90 | symbolic rooted entry q50/q90 | symbolic offset-matched entry q50/q90 |
|---|---:|---:|---:|
| `(317,184)` `001000 -> 1110011000` | `43.84/45.08` | `316/316.9` | `316.1/316.8` |
| `(317,184)` `110000 -> 1111000001` | `64.51/71.03` | `316.4/316.9` | `316.2/316.9` |
| `(317,184)` `010000 -> 1101011111` | `67.77/88.3` | `315.9/316.8` | `316.1/316.8` |
| `(317,184)` `011000 -> 1111010101` | `53.48/56.27` | `316/316.9` | `316.1/316.9` |
| `(317,190)` `100000 -> 1100101010` | `43.57/47.55` | `315.9/316.8` | `315.8/316.8` |
| `(317,190)` `101000 -> 1011100001` | `55.46/61.12` | `315.9/316.9` | `315.8/316.9` |
| `(317,190)` `011000 -> 1111000101` | `38.31/41.93` | `316.3/316.9` | `315.9/316.9` |

The low-entry symbolic tails in these `2000`-attempt runs still sit around
entry bits `304` to `314`, far above the seed-scale integer entries.  The
integer-vs-symbolic gap is therefore not explained by the finite prefix floor
lower bound alone.  It is an entry-scale / parity-residue selection inside the
same canonical cylinder.

This is a better direction than the raw cylinder-count story:

```text
actual trajectory supply
  = same rooted cylinder
  + extremely low one-sided entry residue at the observed orientation
  + then low-loss / high-floor placement
```

The next theoretical target should be an entry-scale sieve:

```text
Pr_symbolic(
  first visible entry <= 2^B
  and canonical rooted cylinder = C
  and low weighted loss / high floor
)
```

Random symbolic sampling will not see the seed-scale tail at length `317`; the
event is hundreds of bits below the natural residue scale.  This points toward
a modular/automaton or dynamic-programming count over residues and Haar-root
constraints, not toward larger naive symbolic sampling.

## Log: Explanatory Integer Cylinder Notebook (2026-06-06)

An explanatory notebook scaffold now exists:

```text
notebooks/nb cycles/integer_cylinder_program_explainer.ipynb
```

It is designed as a logical walkthrough rather than a chronological report:
parity cylinders, Haar cascade and AB floor, integer supply, rooted
two-sided-cylinder lift, same-cylinder bias, entry-scale visibility, correction
budget, and current alternate routes.

The notebook imports a small curated data summary rather than rerunning probes:

```text
data/integer_cylinder_program_summary.json
```

Both files are generated by:

```bash
uv run python tools/build_integer_cylinder_program_notebook.py
```

The notebook is intentionally output-free in git.  Running it renders compact
Bokeh figures from the imported summary data plus lightweight explanatory Haar
examples.

### Plot Rendering Fix (2026-06-07)

The first notebook scaffold used Bokeh's default notebook resources, which can
try to load BokehJS from a CDN.  Some notebook previews fail silently in that
mode, so the generator now emits:

```python
from bokeh.resources import INLINE

output_notebook(resources=INLINE, hide_banner=True)
```

The generated notebook remains output-free, so plots appear only after the
setup cell and plot cells are executed.  A local execution check completed all
`22` cells and produced `21` code outputs in memory.

## Log: Non-D Lemma Confidence Snapshot (2026-06-07)

The current risk is not evenly spread across the program.  The direct Lemma D
route, and especially the same-cylinder low-entry tail, is still the hard
direction.  The other layers look more stable, with different kinds of
confidence.

### Lemma A: Row Supply

Confidence: medium-high for the first-order model.

Fresh audit:

```text
working_data/trajectory_structure_classification_lemma_a_b_audit_20260607.md
```

The regenerated `mtail_*` classification again gives:

```text
log(match/seed) = 2.999 - 0.03530 n,
half-life 19.6 rows.
```

This closely matches the Bernoulli row-cost scale near the active rows, where
the row cost is about `0.033` to `0.035` per row.  That makes the row layer look
mostly like exact-row large deviation plus survival/eligibility, not like an
extra hidden modular obstruction.

Remaining gap: this is still empirical.  It does not prove independence of
survival, row event, and later placement filters.  The higher rows also become
sparse: the `(485,305)` row is empty in the current grid, while the fitted
matched-per-seed prediction is only about `7.37e-7`.

Compute priority: low.  A periodic larger row-supply audit is useful, but this
is not where the main theorem risk currently lives.

### Lemma B: Conditional $m$ Supply

Confidence: medium-high for "no AB-level $m$ supply is being secretly forced."

The same audit keeps showing that the highest nonempty $m$ bands mostly track
the random fixed-row cyclic run-count law:

| row | highest nonempty $m$ band | observed share | random fixed-row share |
|---:|---:|---:|---:|
| `(149,94)` | `40`-`49` | `0.053` | `0.052` |
| `(233,147)` | `60`-`69` | `0.077` | `0.078` |
| `(317,200)` | `80`-`99` | `0.083` | `0.093` |
| `(340,214)` | `80`-`89` | `0.494` | `0.495` |
| `(360,227)` | `90`-`99` | `0.117` | `0.110` |

There are noisy high-row cases, but the main pattern is stable: integer supply
does not appear to push words toward AB alternation.  Supplied words are usually
random-fixed-row typical or moderately elevated in $m$.

Remaining gap: $m$ is too coarse.  Lemma D failed to reduce to $m$, and the
same-cylinder probes show that a word can be in a dangerous rooted cylinder
without being AB-like globally.

Compute priority: low to medium.  A larger high-row $m$ audit can refine
error bars, but it probably will not resolve the hard direction.

### Lemma C: High Floor Equals Low Haar Loss

Confidence: high.

This is the most structural non-D layer.  In the current normalization, high
AB floor and low weighted Haar loss are essentially the same tail:

```text
floor ratio = min reciprocal-prefix weight / AB min weight
loss bits   = log2(AB min weight / min reciprocal-prefix weight)
```

So:

```text
floor ratio = 2^(-loss bits).
```

The symbolic probes add an important empirical side condition: high floor is
not just high $m$.  For `(317,200)`, the `floor >= 0.25` cohort has $m$ top
`87` against AB $m=117$.  For `(401,252)`, the `floor >= 0.25` cohort has
$m$ top `97` against AB $m=149$.  These are low-loss placement events, not
near-AB alternation events.

Remaining gap: the archived symbolic floor scorer gets slow at longer rows
once all correction-budget placement metrics are enabled.  Attempts to smoke
test `(485,305)` interactively at `50k`, `10k`, and even `1k` samples were
stopped because they were not useful as quick checks.  That is a tooling issue,
not evidence against Lemma C.

Compute priority: medium for tooling, low for theory.  The useful next step is
to split the fast floor/loss scorer from the heavier correction-budget metrics,
then run a cheap edge-row C audit.

### Lemma E / Cylinder Tail Layer

Confidence: low to medium, and currently entangled with Lemma D.

The same-cylinder visibility-bias reports changed the picture.  Integer windows
inside a named rooted cylinder are not merely lower in finite-window
$L_F(b)$; their first one-sided parity-cylinder entry is at seed scale.  In
the `(317,184)` and `(317,190)` named cylinders, integer entry-bit medians are
around `38` to `68`, while symbolic rooted and offset-matched completions sit
near `316` bits.

This means the remaining hard object is not:

```text
symbolic word has the same rooted cylinder
```

but rather:

```text
same rooted cylinder
  and first visible one-sided entry <= seed scale
  and low Haar loss / high floor
```

Naive symbolic sampling will not see this tail at length `317`; it is hundreds
of bits below the natural residue scale.  More random symbolic samples are
therefore a poor use of multi-hour compute unless they are replaced by a
residue/automaton or dynamic-programming count.

### Compute Recommendation

Do not spend the next multi-hour run on broad Lemma A/B/C confirmation.  Those
layers deserve periodic audits, but they are not the bottleneck.

The high-value compute directions are:

1. an entry-scale sieve count for fixed named rooted cylinders;
2. an entry-conditioned same-cylinder low-loss tail count;
3. a combined integer scan that records row, cylinder, entry bits, floor/loss,
   and correction-budget ratio on the same rows.

The first two probably need a new dynamic-programming or modular-automaton
probe.  The third can be batched sooner, but it should be treated as evidence
collection rather than a substitute for the entry-scale count.

## Log: Next Paths And Non-Collatz Literature Map (2026-06-07)

The current state is real progress, not just more data.  The program has moved
from a broad "integer words prefer some cylinders" observation to a sharper
candidate obstruction:

```text
fixed row
  + named Haar-rooted two-sided cylinder
  + seed-scale one-sided parity-cylinder entry
  + low Haar loss / high floor
```

That is more mathematical than the earlier raw lift counts.  It also explains
why naive symbolic sampling is failing: at length `317`, the seed-scale entry
event is hundreds of bits below the natural symbolic residue scale.

### Next Best Implementation Path

The next best path is an entry-scale counting prototype, not another broad
random scan.

Define the exact target event:

```text
E(n,u,C,B,L) =
  word has row (n,u),
  canonical Haar-rooted cylinder C,
  first visible one-sided entry <= 2^B,
  weighted loss <= L.
```

Then build in stages:

1. **Small exact prototype.**  For rows where brute force is possible, count
   `E(n,u,C,B,L)` exactly and compare to `tools/probe_window_visibility_measure.py`
   and `tools/probe_cylinder_visibility_bias.py`.
2. **Residue-trie / automaton counter.**  Count starts $x < 2^B$ by reading
   binary digits or parity bits and carrying only the finite state needed for
   row count, current parity prefix, rooted-cylinder automaton state, and floor
   visibility.
3. **Cylinder automaton.**  Add the named two-sided Haar-rooted cylinder as a
   finite pattern constraint around the selected root.  Initially use the known
   named cylinders rather than all possible cylinders.
4. **Weighted-loss filter.**  Add a coarse loss bucket or min-plus weighted
   automaton for low Haar loss.  Exact real-valued loss is not needed at first;
   thresholded rational/interval buckets are enough to estimate the tail.
5. **Transfer-matrix asymptotics.**  Once the finite state is stable, extract
   growth rates from the transfer matrix instead of relying on random samples.
6. **Correction-budget overlay.**  Only after the entry-scale count is in hand,
   combine it with `Xi/R` and endpoint-return data.

The first milestone should be a table like:

```text
row/spec/B/L | exact or DP count | fixed-row symbolic baseline | lift/cost bits
```

for small rows, then the existing `(317,184)` and `(317,190)` named cylinders.

### Available Paths

**Path A: row-local finite automaton / transfer matrix.**

Useful for fixed-row symbolic counts with cylinder and coarse loss constraints.
This is the cleanest proof-shaped path once the state variables are known.  It
will struggle if the entry condition is represented as a raw residue modulo
$2^n$.

**Path B: residue-trie or BDD-style counter over starts below $2^B$.**

Probably the best near-term Lemma D workaround.  Instead of sampling symbolic
words and hoping to see a rare low-entry residue, count the low-entry starts
directly and push their parity words through the row/cylinder/loss filters.

**Path C: SAT/SMT or bit-vector encoding.**

Good as a falsification and exact-small-instance tool.  It can answer "does
there exist a word/start with these constraints?" and sometimes count models.
It is less attractive as the main proof route unless it reveals a compact
invariant.

**Path D: weighted automata / min-plus automata.**

Good for the floor/loss side.  Weighted automata let a finite automaton carry a
cost instead of only accept/reject.  This matches "minimum loss over roots" or
"entry lower-bound cost" once those costs are discretized or represented in a
semiring.

**Path E: symbolic-dynamics / Perron-Frobenius pressure.**

Good after Path A or D produces a finite graph.  It can turn finite-state
counts into exponential rates and compare the cost of row, cylinder, entry,
and loss filters.

**Path F: more multi-hour integer scans.**

Useful only if the output is aligned with the future counter: row, rooted
cylinder, entry bits, loss, floor, and `Xi/R` in one record.  It should not be
the main Lemma D substitute.

### Non-Collatz Literature Pointers

This repo already had scattered notes pointing toward automatic sequences,
symbolic dynamics, and multiplicative-cascade literature.  It did not have a
focused non-Collatz literature map for the current entry-scale workaround.

The useful outside areas are:

- **Automatic sequences and automatic sets.**  Allouche and Shallit's
  *Automatic Sequences* is the standard reference for finite automata in
  number-theoretic sequence problems:
  <https://cs.uwaterloo.ca/~shallit/asas.html>.
- **Walnut / Pecan style automated automata proofs.**  Walnut decides
  first-order statements in Buchi arithmetic and has been used in number theory
  and combinatorics on words:
  <https://arxiv.org/abs/1603.06017> and
  <https://walnut-theorem-prover.github.io/>.  Pecan is a related Buchi-automata
  theorem prover:
  <https://arxiv.org/abs/2102.01727>.
- **Presburger arithmetic via automata.**  This is relevant because modular
  linear constraints and digit encodings can be represented by automata, though
  state blowup is the central danger.  Useful starting points:
  <https://orbi.uliege.be/handle/2268/314884> and
  <https://arxiv.org/abs/cs/0506008>.
- **Weighted automata and semiring costs.**  This is the right language for
  carrying loss, floor, or minimum-entry costs through a finite graph:
  <https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/icalp05dg-final.pdf> and
  the *Handbook of Weighted Automata*:
  <https://link.springer.com/book/10.1007/978-3-642-01492-5>.
- **Analytic combinatorics and transfer matrices.**  Once the event is a
  regular language or finite graph, generating functions and transfer matrices
  give counts and asymptotics:
  <https://ac.cs.princeton.edu/>.
- **Subshifts of finite type and Perron-Frobenius pressure.**  This is the
  dynamical-systems version of the same finite-graph counting idea:
  <https://numdam.org/item/AST_1990__187-188__1_0/> and
  <https://doi.org/10.1016/j.laa.2021.10.003>.

Important caution: the global problem mixes powers of `2` and `3`, and uniform
base-independent finite automata are heavily constrained by Cobham/Semenov-type
phenomena.  So the likely viable object is not one finite automaton for all
rows.  It is a row-local family of automata or transfer matrices, with a
separate argument that its growth rate beats the dangerous symbolic tail.

## Log: Entry-Scale Counter Spike Plan (2026-06-07)

Decision: pursue the Lemma D workaround as a row-local entry-scale counter.

The spike should answer quickly whether the object is computationally coherent:

```text
count fixed-row words or starts satisfying:
  row (n,u),
  optional named/rooted cylinder,
  first visible one-sided entry <= 2^B,
  optional low weighted-loss threshold.
```

First implementation should deliberately be small:

1. exact enumeration for rows where `C(n,u)` is manageable;
2. reuse the current `visibility_entry` and Haar-loss scoring helpers;
3. report entry-bit cohorts and low-loss/cylinder intersections;
4. compare exact word counts against start-count intuition;
5. identify the finite state needed for a trie/automaton counter.

The spike is successful if it produces small-row exact tables and a concrete
state design for the next DP.  It is not required to solve `(317,184)` directly.

### Spike Result: Exact Counter Prototype

Tool:

```text
tools/probe_entry_scale_counter.py
```

Tests:

```text
tests/test_probe_entry_scale_counter.py
```

Reports:

```text
working_data/entry_scale_counter_12_7_exact_seedless_20260607.md
working_data/entry_scale_counter_20_12_exact_seedless_20260607.md
working_data/entry_scale_counter_20_12_cyl00111_exact_seedless_20260607.md
```

The prototype exactly enumerates manageable fixed rows, computes the first
visible one-sided entry of each parity cylinder, and aggregates both word
counts and start counts under entry caps.

For `(20,12)`, all `125970` fixed-row words enumerate quickly.  The all-row
entry distribution is:

| row | words | entry bits q50/q90/top | lower-bound bits q50/q90/top | loss q50/q90/top |
|---:|---:|---:|---:|---:|
| `(20,12)` | `125970` | `18.999/19.847/20.000` | `1.585/3.459/8.000` | `1.042/1.603/2.173` |

Entry cap counts:

| cap bits | entry words | starts `<= cap` | start density |
|---:|---:|---:|---:|
| `8` | `8` | `8` | `0.03125` |
| `12` | `487` | `487` | `0.118896` |
| `16` | `7922` | `7922` | `0.12088` |
| `20` | `125970` | `125970` | `0.120134` |

The `20`-bit density equals the exact row frequency
`C(20,12)/2^20 = 0.120134...`, which is a useful sanity check.  For caps below
the row length, each accepted word contributes at most one start, so the word
and start counts agree.

The rooted-cylinder layer also composes cleanly.  At incoming depth `2` and
outgoing depth `3`, the top rooted cylinders for `(20,12)` are:

| incoming | outgoing | words | share | entry<=12 | entry<=16 |
|---|---|---:|---:|---:|---:|
| `00` | `111` | `64515` | `0.512146` | `249` | `4045` |
| `10` | `111` | `30270` | `0.240295` | `110` | `1971` |
| `00` | `110` | `21000` | `0.166706` | `80` | `1284` |
| `10` | `110` | `10185` | `0.0808526` | `48` | `622` |

For the nonempty cylinder `incoming=00, outgoing=111`, the cap and loss filters
remain stable:

| filter | words | cap bits | entry words | start density |
|---|---:|---:|---:|---:|
| cylinder | `64515` | `12` | `249` | `0.060791` |
| cylinder | `64515` | `16` | `4045` | `0.0617218` |
| cylinder & loss<=1 | `18225` | `12` | `90` | `0.0219727` |
| cylinder & loss<=1 | `18225` | `16` | `1181` | `0.0180206` |

Interpretation:

1. The target event is coherent and exactly measurable on small rows.
2. Entry cap, rooted-cylinder, and Haar-loss filters can be composed in one
   table without changing definitions.
3. The entry event is better viewed as a start-count problem than as naive
   symbolic word sampling.
4. A simple all-row finite automaton is not yet justified.  The next prototype
   must show compression of the `x < 2^B` start set, probably by a trie,
   BDD-like structure, interval splitting, or a row-local weighted automaton.

Concrete next DP state target:

```text
partial start interval / residue prefix
  + current accelerated affine form on that interval
  + step index
  + one-count
  + rolling rooted-cylinder window data
  + coarse Haar-loss / floor bucket
```

The next spike should measure state growth on `(20,12)` and maybe `(24,14)`
against the exact counter before any long run.

### Spike Result: Start-Trie State Growth

Tool:

```text
tools/probe_entry_trie_state_growth.py
```

Tests:

```text
tests/test_probe_entry_trie_state_growth.py
```

Reports:

```text
working_data/entry_trie_state_growth_20_12_seedless_20260607.md
working_data/entry_trie_state_growth_24_14_seedless_20260607.md
working_data/entry_trie_state_growth_317_184_smallcaps_seedless_20260607.md
```

This probe counts starts `1 <= x <= 2^B` whose first `n` accelerated parity
bits have row `(n,u)`.  It uses a memoized low-bit trie state:

```text
remaining steps
remaining start bits
odd affine multiplier mod 2^steps
affine offset mod 2^steps
remaining one-count
```

It deliberately ignores rooted cylinders and Haar loss.  The question is only
whether the entry/start side has enough state merging to justify adding the
harder filters.

For `(20,12)`, the trie exactly matches the word-side entry counter:

| cap bits | row starts | exact word count | states | naive starts | naive/states |
|---:|---:|---:|---:|---:|---:|
| `8` | `8` | `8` | `281` | `256` | `0.911` |
| `12` | `487` | `487` | `2820` | `4096` | `1.45` |
| `16` | `7922` | `7922` | `4330` | `65536` | `15.1` |
| `20` | `125970` | `125970` | `4378` | `1048576` | `240` |

For `(24,14)`, exact word-side comparison was skipped because
`C(24,14)=1961256`, but the state growth remains good when `B` approaches
`n`:

| cap bits | row starts | states | naive starts | naive/states |
|---:|---:|---:|---:|---:|
| `12` | `519` | `3301` | `4096` | `1.24` |
| `16` | `7638` | `15582` | `65536` | `4.21` |
| `20` | `122081` | `17324` | `1048576` | `60.5` |
| `24` | `1961256` | `17372` | `16777216` | `966` |

This is encouraging for row-local transfer-matrix counting near full row scale.
But it does not solve the active entry-scale regime.

For `(317,184)` and small caps, the counts are zero and compression is weak:

| cap bits | row starts | states | naive starts | naive/states |
|---:|---:|---:|---:|---:|
| `8` | `0` | `281` | `256` | `0.911` |
| `12` | `0` | `3308` | `4096` | `1.24` |
| `16` | `0` | `41109` | `65536` | `1.59` |

An attempted `(317,184)` mid-cap run at `B=20,24` was stopped after roughly
`23` seconds without producing a report.  That is enough to flag the direct
low-bit start trie as the wrong main route for the real `B << n` regime.

Interpretation:

1. The recurrence and endpoint convention are correct: it matches exact
   word-side entry counts on `(20,12)`.
2. The trie is useful when cap bits approach row length, because row-count
   pruning and memoization collapse much of the tree.
3. The trie is not enough when `B` is much smaller than `n`, which is exactly
   the current length-317 entry-scale situation.
4. The next compression attempt should move from concrete starts to parity-word
   residue comparison: count fixed-row words whose parity-cylinder residue and
   floor lower bound place first entry below `2^B`, while carrying cylinder and
   loss constraints on the word side.

Next viable direction:

```text
word-side automaton / DP:
  build parity word left-to-right,
  carry row count and rooted-cylinder window,
  update parity-cylinder residue comparison to 2^B without materializing residue,
  carry coarse Haar-loss state,
  compare against exact small-row counter.
```

This reframes the finite-state problem around the residue-construction
recurrence rather than around every start below the cap.

### Clarification: Why The Small Rows Looked Better

The favorable small-row behavior is mostly explained by the relationship
between the entry cap `B` and the row length `n`.

When `B` is close to `n`, the cap `2^B` covers most or all of the parity
modulus `2^n`.  In the extreme `B=n`, every length-`n` parity cylinder has one
representative in `[0,2^n)`, so counting starts with row `(n,u)` is essentially
the binomial fixed-row count.  The start trie can then merge aggressively near
the end of the recursion, where the remaining modulus is small and many affine
states coincide.

That is what happened in the exact small rows:

```text
(20,12), B=20:
  2^20 starts -> 4378 states -> exact row count 125970

(24,14), B=24:
  2^24 starts -> 17372 states -> row count 1961256
```

This is useful, but it is not the active Lemma D regime.

For the length-`317` entry-scale problem, `B` is much smaller than `n`.  If
`B<n`, then `2^B` is below the parity modulus `2^n`, so a word contributes
below the cap only when its canonical parity-cylinder residue is itself small.
Ignoring the floor lower bound for the moment, the condition is essentially:

```text
1 <= r_b <= 2^B,
```

where `r_b` is the unique residue in `[0,2^n)` realizing the word.  The floor
condition adds:

```text
L_F(b) <= r_b.
```

So for `B<n`, low entry is not many lifts of the same word.  It is a
high-zero-prefix condition on the parity-cylinder residue.  The low-bit start
trie enumerates those small residues directly, which is why it has weak
compression when `B << n`.

This is probably the important thing hiding in the failed mid-cap run:

```text
wrong compression axis:
  starts x < 2^B

better compression axis:
  words whose generated parity-cylinder residue has top n-B bits equal to 0
```

The next DP should therefore build parity words and the parity-cylinder residue
bits together.  The condition `r_b < 2^B` becomes "all generated residue bits
from positions `B` through `n-1` are zero," while row count, rooted cylinder,
and coarse loss live naturally on the same word-building process.

### Spike Result: Suffix Residue-Basis DP

Tool:

```text
tools/probe_residue_basis_state_growth.py
```

Tests:

```text
tests/test_probe_residue_basis_state_growth.py
```

Report:

```text
working_data/residue_basis_state_growth_20_12_seedless_20260607.md
```

This spike tried the most direct parity-word basis: build the word from right
to left.  If a suffix has residue `s mod 2^m`, prepending one bit updates the
residue modulo `2^{m+1}` by:

```text
prepend 0:  r = 2s
prepend 1:  r = (2s - 1) / 3  mod 2^{m+1}
```

The recurrence is correct; tests verify it reconstructs the existing
`parity_cylinder_residue` values and matches exact low-entry counts.

But the attempted shortcut failed.  One cannot safely prune suffix residues
above the final cap before the full word is built.  Prepending more parity bits
changes the lower residue class, so an intermediate suffix residue above
`2^B` can later become a full-word residue below `2^B`.

After correcting that, the `(20,12)` result is exact but not compressive:

| cap bits | count | exact word count | peak states | transitions |
|---:|---:|---:|---:|---:|
| `8` | `8` | `8` | `125970` | `742898` |
| `12` | `487` | `487` | `125970` | `742898` |
| `16` | `7922` | `7922` | `125970` | `742898` |

The peak state count is the full fixed-row count, independent of the cap.  So
the naive suffix residue basis is worse than the start trie for this purpose.

Current interpretation:

1. Right-to-left residue construction is a good correctness oracle.
2. It is not the Lemma D compression mechanism.
3. The only plausible parity-word basis left is the left-to-right triangular
   residue-bit generator, because it creates residue bits in the order needed
   to enforce "bits `B` through `n-1` are zero."
4. The risk in that left-to-right basis is state size: computing residue bit
   `i` requires enough 2-adic prefix-affine information to know the parity of
   the current prefix value.

Next spike, if continuing this route:

```text
left-to-right residue-bit automaton:
  generate residue bits in increasing order,
  force lift_bit=0 for i >= B,
  carry row count,
  measure whether prefix-affine states merge after quotienting by the modulus
  actually needed for the next residue bit.
```

This is a narrower and more dangerous spike than the suffix basis.  It is also
the first one that directly matches the condition "top n-B residue bits are
zero."

### Spike Result: Left-To-Right Triangular Residue Bits

Tool:

```text
tools/probe_triangular_residue_state_growth.py
```

Tests:

```text
tests/test_probe_triangular_residue_state_growth.py
```

Reports:

```text
working_data/triangular_residue_state_growth_20_12_seedless_20260607.md
working_data/triangular_residue_state_growth_24_14_seedless_20260607.md
working_data/triangular_residue_state_growth_317_184_smallcaps_seedless_20260607.md
working_data/triangular_residue_state_growth_317_184_midcaps_seedless_20260607.md
```

This spike branches on the low residue/lift bits first.  For the first `B`
steps it branches on lift bit `0/1`; after that the entry cap forces lift bit
`0`.  The state carries a weighted quotient of the current lifted value:

```text
current value mod 2^remaining_steps
current lift multiplier mod 2^remaining_steps
one-count so far
```

This is the left-to-right triangular form of the parity-cylinder residue
construction.  It is closer to the start trie than to the suffix word DP, but
the coordinate is better: after the cap bits are chosen, many residues merge
into the same future trajectory state.

Correctness checks:

- it matches the start-trie row count on small rows;
- it matches the exact word-side entry counter on `(12,7)` and `(20,12)`;
- it preserves the inclusive cap convention `1 <= r <= 2^B`.

For `(20,12)`, it is much more compressed than the exact suffix word basis and
somewhat more compressed than the start trie:

| cap bits | count | exact word count | peak states | transitions |
|---:|---:|---:|---:|---:|
| `8` | `8` | `8` | `127` | `1164` |
| `12` | `487` | `487` | `1086` | `5942` |
| `16` | `7922` | `7922` | `1086` | `8628` |
| `20` | `125970` | `125970` | `1086` | `8756` |

For `(24,14)`, it also stays small:

| cap bits | count | peak states | transitions |
|---:|---:|---:|---:|
| `12` | `519` | `1529` | `11206` |
| `16` | `7638` | `3970` | `30841` |
| `20` | `122081` | `3970` | `34616` |
| `24` | `1961256` | `3970` | `34744` |

Most importantly, it reaches the length-`317` low-entry regime that defeated
the direct start trie:

| row | cap bits | count | density | peak states | transitions |
|---:|---:|---:|---:|---:|---:|
| `(317,184)` | `8` | `0` | `0` | `127` | `7965` |
| `(317,184)` | `12` | `0` | `0` | `1535` | `44187` |
| `(317,184)` | `16` | `0` | `0` | `19275` | `484271` |
| `(317,184)` | `20` | `4` | `3.8147e-06` | `246912` | `6399497` |
| `(317,184)` | `24` | `608` | `3.62396e-05` | `3213595` | `87894339` |

Interpretation:

1. This is the first entry-scale counter that reaches length `317` and finds
   nonzero low-entry row supply without random sampling.
2. The state count still grows quickly with `B`; this is not yet a proof-grade
   automaton.
3. The route is alive because it counts the correct rare row/entry event in
   minutes/seconds rather than needing symbolic rare-event sampling.
4. The next risk is adding constraints without destroying compression:
   rooted-cylinder windows, then coarse loss buckets.

The next spike should not jump straight to all Lemma D filters.  It should add
one small constraint at a time:

```text
triangular residue row counter
  -> add outgoing/incoming rooted cylinder at shallow depth
  -> compare to exact small-row cylinder counter
  -> then add coarse Haar-loss bucket or representative replay
```

The likely problem is that weighted states merge many residues.  A rooted
cylinder or Haar-loss filter may require either:

- carrying extra finite window data in the state, reducing merges; or
- retaining compact representatives / histograms under each merged state and
  filtering after the row-entry count.

That is the next concrete risk.

## Log: Regroup After Triangular Residue Spike (2026-06-07)

The triangular residue counter is a live edge, but it is also a complexity
warning.  It can count the rare row/entry event at length `317`, yet adding
rooted cylinders and Haar loss may erase the compression.  We should not treat
this as the only route unless the alternatives are explicitly dead.

### Current Map

There are two different goals that should not be conflated:

```text
Goal 1: explain integer supply
  why actual trajectories enter certain rooted cylinders at seed scale.

Goal 2: obstruct cycles
  show dangerous high-floor / low-loss candidates cannot close.
```

The parity-residue route attacks Goal 1 directly.  It tries to explain the
same-cylinder entry-scale selection:

```text
integer trajectory supply
  -> low one-sided parity-cylinder entry
  -> rooted-cylinder / low-loss tail
```

This is mathematically honest but hard.  It is close to full parity-word
complexity, and that is exactly the danger.

The possible escape is to attack Goal 2 more directly and use integer supply
only as evidence or a later filter.

### Live Channels

**1. Triangular residue / entry-scale counter.**

Status: live but complex.

Evidence:

```text
(317,184), B=20: 4 low-entry row starts
(317,184), B=24: 608 low-entry row starts
```

This is the only current tool that exactly reaches the length-`317` low-entry
row event without random rare-event sampling.  But it is not yet a theorem
route.  The next risk is whether shallow rooted-cylinder constraints destroy
the state merging.

Use this only in small increments:

```text
row + entry
  -> add shallow cylinder
  -> compare exact small rows
  -> then add coarse loss
```

Do not jump straight to full Lemma D.

**2. Correction-budget / `Xi/R` obstruction.**

Status: strongest non-residue escape hatch.

The correction-budget probes show that supplied integer windows have extremely
small `Xi/R` in the rows we care about.  Examples:

```text
(317,200): top Xi/R about 3.852e-06 in the 50k correction-budget panel.
(317,184): Xi/R q50/q90/top round to 0.000/0.000/0.000 in the 250k broad tail.
(317,190): same broad-tail picture, with Xi/R far below 1.
```

The torus closure report is even more direct for the few positive `(317,200)`
records:

```text
Xi/R top about 1.78e-07,
Xi - R about -0.00749985.
```

This channel may bypass detailed parity-cylinder supply.  Instead of proving
"integer supply avoids dangerous words," prove something closer to:

```text
even if a word has high floor / low loss,
cycle closure requires a correction budget Xi that the row/profile cannot
provide above the verified minimum scale.
```

This is promising because it talks about closure scale rather than exact
residue supply.  It still needs careful math: `Xi` is a candidate-coordinate
budget, and the current evidence is empirical plus row/profile cap inequalities.

Next probe:

```text
symbolic correction frontier:
  fixed rows (317,184), (317,190), (317,200), (401,252)
  condition on low loss / high floor
  maximize Xi/R or row/profile bound
  ask whether any symbolic dangerous word can even approach Xi/R = 1.
```

If the symbolic frontier is also far below `1`, this becomes a serious
non-residue route.

**3. Deterministic floor/loss structure.**

Status: stable supporting lemma, not enough alone.

High floor is low Haar loss:

```text
floor ratio = 2^(-loss bits).
```

This avoids residue complexity completely.  The problem is that it classifies
dangerous symbolic words but does not say whether integer supply reaches them
or whether they close.  It becomes useful when paired with correction budget:

```text
low loss / high floor
  -> constrained correction distribution
  -> Xi/R obstruction.
```

Next probe:

```text
fast symbolic floor/loss scorer split from heavier metrics,
then search low-loss cohorts for maximal correction budget.
```

**4. Endpoint / torus closure.**

Status: good obstruction signal, poor first-layer supply model.

Endpoint return has weak correlation with floor/loss in broad scans.  That made
it a bad explanation of integer supply.  But torus closure metrics may still be
useful as a final closure obstruction because the observed `Xi-R` gaps are
large and negative.

Use this as a final filter, not as the first supply theorem.

### Mostly Diagnostic Channels

**Raw `$m$`.**  Useful null model.  Too coarse for Lemma D.

**Raw cylinder lift.**  Real empirical signal, but not sufficient after the
same-cylinder entry-scale result.

**Raw residue divisibility / `$D \mid \rho$`.**  Historically slippery.  Avoid
making this the main route unless the triangular counter reveals a small finite
state quotient.

**Broader integer scans.**  Useful only if they record the joint fields needed
for the next theorem:

```text
row, entry bits, rooted cylinder, loss/floor, Xi/R, endpoint return.
```

More unstructured scans will not clarify the bottleneck.

### Recommendation

We have more than one live edge, but only one exact supply edge.

Short-term priority should shift from "explain all integer supply" to
"find a closure obstruction that avoids needing to explain all integer supply."

The next best probe is therefore not another residue/cylinder automaton.  It is
a symbolic correction-budget frontier:

```text
Can any fixed-row low-loss/high-floor symbolic word produce Xi/R near 1?
```

If the answer is no across the dangerous rows, the program can pivot toward a
deterministic closure-budget lemma and use the triangular residue counter only
as supporting evidence.  If the answer is yes, then we know the correction
channel alone is insufficient and must return to entry-scale supply.

Concrete next step:

```text
build a fast symbolic correction-frontier probe:
  row
  sample or optimize fixed-row words
  condition on loss <= L / floor >= F
  report max Xi/R, row-bound Xi/R, profile-bound Xi/R,
  compare to integer supplied records.
```

This probes a different axis and directly tests whether there is a way around
full parity-residue complexity.

## Log: Xi/R Inventory And Symbolic Correction Refresh (2026-06-07)

We looked for the possible duplicate result.

The tiny $\Xi/R$ result **was already recorded** for supplied integer windows,
not as a purely symbolic fixed-row statement:

- `working_data/correction_budget_bounds_panel_65_401_50k_seed20260606.md`
  records top supplied-window $\Xi/R$ around `3.852e-06` for $(317,200)$,
  with row/profile upper bounds still far below `1`.
- `working_data/integer_tail_broad_xi_317_184_190_250k_seed20260606.md`
  records the broad $(317,184)$ and $(317,190)$ tails with $\Xi/R$ rounding to
  `0.000/0.000/0.000`.
- `working_data/torus_closure_forward_317_200_120k_seed20270603.md`
  records positive torus-closure witnesses with top $\Xi/R \approx
  1.78\times 10^{-7}$ and $\Xi-R \approx -0.00749985$.

The same search also re-confirmed that total word-only candidate correction is
not a filter:

```math
\Xi_{\text{cycle}}(b)/R(n,u)=1
```

for every positive-denominator symbolic word.  So the live symbolic question is
not "can a symbolic word make total $\Xi/R$ near `1`?"  It always does, by the
rational candidate-cycle identity.  The live question is distributional:

```text
high floor / low loss
  -> how concentrated can the forced candidate correction load be?
```

The previous high-row symbolic floor reports did not include the current
candidate correction fields.  I refreshed four dangerous rows with 20,000
fixed-row symbolic samples after replacing repeated full cyclic `rho_vector`
evaluation by the cycle-coordinate recurrence in `candidate_cycle_numerators`.

Reports:

- `working_data/symbolic_floor_correction_frontier_317_184_20k_seed20260607.md`
- `working_data/symbolic_floor_correction_frontier_317_190_20k_seed20260607.md`
- `working_data/symbolic_floor_correction_frontier_317_200_20k_seed20260607.md`
- `working_data/symbolic_floor_correction_frontier_401_252_20k_seed20260607.md`

Key high-floor / low-loss frontier rows:

| row | cohort | count | floor top | cand top1 top | cand top5 top |
|---:|---|---:|---:|---:|---:|
| $(317,184)$ | floor $\ge 0.2$ | 20 | 0.253 | 0.030 | 0.135 |
| $(317,184)$ | loss $\le 2.5$ | 47 | 0.253 | 0.033 | 0.149 |
| $(317,190)$ | floor $\ge 0.2$ | 83 | 0.284 | 0.034 | 0.164 |
| $(317,190)$ | loss $\le 2.5$ | 179 | 0.284 | 0.037 | 0.172 |
| $(317,200)$ | floor $\ge 0.2$ | 136 | 0.303 | 0.035 | 0.158 |
| $(317,200)$ | loss $\le 2.5$ | 349 | 0.303 | 0.039 | 0.179 |
| $(401,252)$ | floor $\ge 0.2$ | 15 | 0.235 | 0.027 | 0.125 |
| $(401,252)$ | loss $\le 2.5$ | 50 | 0.235 | 0.031 | 0.143 |

Interpretation:

1. This is **not** another tiny-integer-$\Xi/R$ result.  It is the missing
   high-row symbolic correction-distribution check.
2. The symbolic dangerous cohorts do not show concentrated correction spikes.
   In these samples, increasing floor / lowering loss drives candidate top-1
   correction share down to about `0.03--0.04`, and top-5 to about
   `0.12--0.18`.
3. Arbitrary fixed-row symbolic words can have much larger concentration
   tails; the high-floor / low-loss filter suppresses them.
4. The dominant candidate correction index remains rooted at the Haar minimum
   in these summaries, so the issue is not displacement of the dominant term.
   The issue is that high floor spreads the correction load over many low
   candidate coordinates.

This suggests a cleaner replacement for the sloppy "symbolic $\Xi/R$ frontier"
phrase:

```text
symbolic correction-distribution frontier:
  high floor / low loss
  -> bounded Lorenz prefixes for candidate correction shares
  -> no single low-rho spike can carry closure pressure.
```

That is still not a cycle obstruction by itself.  It becomes useful only when
paired with an integer scale/cap statement: supplied windows are many bits
above their candidate scale, and high-floor symbolic words do not provide a
concentrated correction spike that could cheaply repair that scale gap.

## Log: Channel Status After Symbolic Correction Refresh (2026-06-07)

Does the correction-distribution refresh close the channel?

Answer: it closes the **standalone** channel, but not the coupled one.

Closed:

```text
symbolic word alone
  -> total candidate Xi/R near or below 1
  -> obstruction
```

This is dead because total candidate $\Xi_{\text{cycle}}/R$ is identically
`1` for every positive-denominator candidate word.

Also probably closed:

```text
high floor / low loss
  -> a small number of low-rho coordinates carry most correction
  -> use one spike to force contradiction
```

The 20k symbolic refresh points in the opposite direction.  High floor and low
loss make the candidate correction load **more diffuse**, not more spiky.

Still live:

```text
integer scale gap
  + row/profile correction caps
  + symbolic correction diffusion
  -> closure obstruction
```

This route says: supplied integer windows are too high above the reciprocal
scale needed for $\Xi=R$, and the corresponding high-floor symbolic words do
not contain a concentrated correction source that could cheaply compensate.

The exact missing bridge is:

```text
same word, high floor / low loss, actual integer scale gap g
  -> actual Xi/R is bounded by a row/profile/diffusion function of g
```

If that bridge can be made deterministic, this becomes a serious way around
full parity-residue complexity.  If it cannot, correction budget remains an
excellent diagnostic but not a theorem route.

### Remaining Options

**1. Coupled scale/cap frontier.**

Best next correction-budget path.  Build a symbolic frontier that reports, for
each low-loss/high-floor word:

```text
candidate min bits
run-profile cap bits for Xi=R
candidate Lorenz prefixes
low-rho coordinate counts
floor/loss
```

This avoids the false total-$\Xi/R$ target.  The question becomes whether the
dangerous symbolic words have enough low candidate coordinates, at compatible
run-profile scale, to survive the observed integer scale gaps.

**2. Prove a Lorenz/majorization lemma.**

The symbolic evidence suggests:

```text
high floor / low loss
  -> bounded candidate correction Lorenz prefixes
```

This is proof-facing and does not need integer supply at first.  Existing exact
small-row Lorenz reports remain useful testbeds.  The likely proof language is
majorization / smoothing of cyclic run profiles, not parity-word randomness.

**3. Return to exact supply, but only incrementally.**

The triangular residue counter remains the only exact length-317 supply edge:

```text
row + low entry scale
  -> add shallow rooted cylinder
  -> then add coarse loss bucket
```

This is still live, but it is the complexity-heavy route.  It should be used
to test whether integer supply reaches the symbolic dangerous classes, not as
the first explanation for everything.

**4. Hybrid closure filter.**

Use integer scans only where they record the joint fields:

```text
row, entry bits, rooted cylinder, floor/loss, scale gap, Xi/R, endpoint return
```

Then compare supplied windows against symbolic scale/cap frontiers.  This is
empirical, but it tells us whether a proposed deterministic lemma is even
aimed at the right obstruction.

### Current Priority

Do not spend more time on raw symbolic $\Xi/R$ or raw parity-word structure.
The next useful spike is the coupled scale/cap frontier.  It should answer:

```text
Among low-loss/high-floor symbolic words,
what is the best possible correction-cap profile once scale is imposed?
```

If that frontier is still far from closure, the correction-budget channel
stays alive as a theorem route.  If it has near-closure witnesses, then the
program has to return to exact integer supply and show those witnesses are not
arithmetically supplied.

## Log: Coupled Scale/Cap Frontier Probe (2026-06-07)

Implemented `tools/probe_symbolic_scale_cap_frontier.py`.

This probe stays close to the recurrence structure:

```text
rho_j / D candidate coordinates
  -> candidate minimum scale
  -> run-profile cap for Xi=R
  -> imposed scale-gap Xi/R upper bounds
```

The key record field is:

```text
profile slack bits = profile cap bits - candidate min bits
```

Interpretation: if an actual integer realization of the same word has local
minimum scale more than this many bits above the rational candidate minimum,
then the run-profile correction cap is already below $\Xi=R$.

Reports:

- `working_data/symbolic_scale_cap_frontier_317_184_20k_seed20260607.md`
- `working_data/symbolic_scale_cap_frontier_317_190_20k_seed20260607.md`
- `working_data/symbolic_scale_cap_frontier_317_200_20k_seed20260607.md`
- `working_data/symbolic_scale_cap_frontier_401_252_20k_seed20260607.md`

Dangerous cohort summary for `floor>=0.2 & loss<=2.5`:

| row | count | candidate min bits top | profile slack top | cap at +4 bits top | cap at +8 bits top | top1 top | top5 top |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $(317,184)$ | 20 | -0.7225 | 2.239 | 0.3193 | 0.02065 | 0.02987 | 0.1347 |
| $(317,190)$ | 83 | 0.07395 | 2.422 | 0.3503 | 0.02239 | 0.03378 | 0.1643 |
| $(317,200)$ | 136 | 11.45 | 2.242 | 0.2957 | 0.01848 | 0.03454 | 0.1583 |
| $(401,252)$ | 15 | 3.692 | 2.237 | 0.2959 | 0.01853 | 0.02702 | 0.1248 |

This is the first coupled scale/cap result that looks structurally sharp.

Main read:

1. High floor / low loss leaves only about `2.2--2.4` bits of profile slack in
   these sampled dangerous cohorts.
2. Imposing a `+4` bit scale gap already lowers the profile correction cap to
   at most about `0.30--0.35` of closure.
3. Imposing a `+8` bit scale gap lowers it to about `0.02` of closure.
4. Candidate correction remains diffuse: top-1 is about `0.03`, top-5 about
   `0.12--0.16`.

So for **supplied windows**, the correction-budget obstruction is very strong:
integer windows with observed scale gaps of many bits cannot be near closure
inside these high-floor cohorts.

For **actual cycles**, the caveat is crucial.  A true integral cycle for a word
would live exactly at the rational candidate coordinates, not at an arbitrary
scaled copy.  Therefore the remaining theorem bridge is not "prove scale gap"
in the abstract.  It is:

```text
high floor / low loss
  -> small candidate minimum and small slack
  -> exact integrality / minimum-value obstruction.
```

This is closer to the recurrence work and less close to full parity-word
randomness.  The candidate minima in the dangerous samples are tiny:

- $(317,184)$ dangerous words have candidate minimum below `1`, so a positive
  integral cycle is immediately impossible for those sampled words.
- $(317,190)$ dangerous words have candidate minimum around `1`.
- $(317,200)$ dangerous words have candidate minimum below about `2^12`.
- $(401,252)$ dangerous words have candidate minimum below about `2^4`.

If an exact or branch-and-bound symbolic envelope can prove comparable
candidate-minimum upper bounds for all dangerous words in a row class, then the
cycle obstruction can move to a finite minimum check:

```text
candidate coordinate recurrence
  + high floor / low loss envelope
  -> minimum candidate coordinate <= B
  -> no nontrivial integral cycle with minimum <= B.
```

That is a plausible path that stays near the new recurrence structure.  It is
not clean yet, and the sample frontier might miss rare extremizers, but it is
not simply closed.  It changes the next risk from "does Xi/R close?" to:

```text
Can we prove an exact candidate-min / profile-slack envelope for
high-floor low-loss words?
```

### Next Risk

Build an optimization or certified branch-and-bound version of the scale/cap
frontier:

```text
fixed row
floor/loss threshold
maximize candidate min bits
maximize profile slack bits
track low-rho counts and Lorenz prefixes
```

If the certified maxima stay small, the channel becomes proof-facing.  If a
rare symbolic word has both high floor and large candidate minimum / large
profile slack, then the coupled correction channel is only diagnostic and the
program must fall back to exact residue/integrality supply.

## Log: Exact Scale/Cap Certification Baseline (2026-06-08)

Implemented `tools/probe_scale_cap_exact_frontier.py` as the first
certification scaffold for the coupled scale/cap question.  It exhaustively
enumerates small fixed rows, reuses the existing scale/cap scoring from
`tools/probe_symbolic_scale_cap_frontier.py`, and reports exact maxima plus
Pareto frontiers for:

```text
candidate minimum bits
profile slack bits
profile correction cap after imposed +g scale bits
```

Reports:

- `working_data/scale_cap_exact_frontier_rows_le250k_20260608.md`
- `working_data/scale_cap_exact_frontier_high_floor_rows_le250k_20260608.md`
- `working_data/scale_cap_exact_frontier_relative_rows_le250k_20260608.md`

The first exact check is mostly a calibration warning.  The large-row sampled
threshold `floor>=0.2` is not row-comparable at these small rows.  For example,
in row $(20,12)$, all `125970` words pass `floor>=0.2`, and `124690` pass
`floor>=0.25`.  Small-row exact work therefore needs either genuinely high
absolute thresholds or row-relative top-floor cohorts.

Once the high-floor tail is actually selected, the exact frontier points in
the same direction as the sampled large-row probe.  In row $(20,12)$:

| cohort | count | max candidate-min bits | max profile slack bits | max cap at +8 bits |
|---|---:|---:|---:|---:|
| all | `125970` | `2.2016` | `1.5684` | `0.012508` |
| `floor>=0.8` | `1330` | `2.2016` | `0.43798` | `0.0055358` |
| `floor>=0.9` | `55` | `2.2016` | `0.21261` | `0.0047354` |
| `floor>=0.95` | `5` | `2.2016` | `0.12029` | `0.0044419` |
| top floor `0.01` | `1270` | `2.2016` | `0.40182` | `0.005407` |
| top floor `0.05` | `6300` | `2.2016` | `0.59223` | `0.0061603` |

The exact small-row read is:

1. High-floor filtering strongly reduces profile slack, even when the best
   candidate minimum remains the AB-like word.
2. Row-relative top-floor cohorts are the right small-row analogue of the
   large-row dangerous tail.
3. The `+8` scale-gap profile cap is already below `0.01` in these exact
   high-floor rows, lower than the sampled large-row `~0.02` because the
   selected small-row high-floor tail is much closer to the AB extremizer.

This is not yet the desired branch-and-bound theorem.  It is the exact
baseline needed to build one: the next tool should preserve these summaries
while replacing full word enumeration by a certified recurrence over partial
rows, floor/loss bounds, and cached rooted profiles.

## Log: Exact Scale/Cap AB Witness Audit (2026-06-08)

Implemented `tools/probe_scale_cap_ab_witness_audit.py` to inspect whether the
exact scale/cap frontier witnesses are genuinely AB-neighborhood objects.  The
audit keeps the exact scorer fixed and adds cyclic AB diagnostics:

```text
minimum cyclic Hamming distance to AB
AB-weighted mismatch cost over cyclic AB alignments
Hamming count at the best weighted alignment
local-minimum / max-one-run / max-zero-run deltas
```

Report:

- `working_data/scale_cap_ab_witness_audit_rows_le250k_20260608.md`

The weighted mismatch cost is a weighted-Hamming analogue: mismatched positions
are charged by the AB-rooted one-potential at that position, normalized by the
AB reciprocal-prefix weight.  This captures both removing a high-leverage AB
one and inserting a one into a high-leverage zero slot.

Main read from the exact rows:

1. The high-floor Pareto witnesses are AB-local.  In row $(20,12)$, the
   `floor>=0.9` cohort has only two Pareto witnesses: the AB necklace itself
   and a Hamming-`2`, weighted-cost `0.13239` rearrangement with unchanged
   local-minimum and run maxima.  The `floor>=0.8` Pareto edge extends through
   Hamming `4` and `6`, still mostly with zero run-stat deltas.
2. The same pattern appears in $(16,9)$ and $(16,10)`: `floor>=0.9` and
   top-floor `1%` witnesses are Hamming `0` or `2` from AB, with weighted costs
   around `0.12--0.17`.
3. Large profile slack is available only by leaving the high-floor edge.  In
   row $(20,12)$, the all-row best-slack witness has floor `0.2789`, loss
   `1.842`, and run deltas `-3/3/3`; it is not a dangerous high-floor witness.
   The top-floor `5%` best-slack witness is farther out at Hamming `8` and
   weighted cost about `0.54`, with floor `0.721`.

So the exact small-row evidence now separates two regimes:

```text
high floor / low loss / Pareto candidate-min edge
  -> AB-local, small weighted moves, nearly unchanged run profile

larger profile slack
  -> lower floor, larger weighted displacement, run-profile drift
```

This makes the next certified optimizer more focused.  A useful branch-and-bound
prototype should first certify the AB-local high-floor edge using weighted
move cost and run-profile state, then only broaden to full-row search if that
local envelope fails to explain the Pareto frontier.

## Log: Weighted AB-Local Scale/Cap Optimizer (2026-06-08)

Implemented `tools/probe_scale_cap_ab_local_optimizer.py` as the first
weighted AB-local branch-and-bound prototype.  For each cyclic AB alignment, it
enumerates balanced `1->0` / `0->1` move subsets under:

```text
swap count <= S
AB-weighted mismatch cost <= W
```

The position-subset generation is pruned by weighted cost, deduplicated across
cyclic AB rotations, scored by the existing scale/cap scorer, and compared to
the exact full-row frontier when the row is small enough.

Reports:

- `working_data/scale_cap_ab_local_optimizer_rows_le250k_w020_s2_20260608.md`
- `working_data/scale_cap_ab_local_optimizer_rows_le250k_w035_s3_20260608.md`
- `working_data/scale_cap_ab_local_optimizer_rows_le250k_w060_s4_20260608.md`
- `working_data/scale_cap_ab_local_optimizer_rows_23_24_w020_s2_noexact_20260608.md`
- `working_data/scale_cap_ab_local_optimizer_rows_23_24_w035_s3_stream_noexact_20260608.md`

Budget ladder read:

1. `W=0.20`, `S=2` is already enough to certify the strict high-floor edge in
   exact rows.  In row $(20,12)$ it searches only `661` local words out of
   `125970`, but exactly recovers candidate-minimum, profile-slack, and
   `+8` cap optima for `floor>=0.9`, `floor>=0.95`, and their low-loss
   intersections.  It misses the looser `floor>=0.8` slack optimum by
   `0.068862` bits.
2. `W=0.35`, `S=3` is enough to certify the `floor>=0.8` edge in the exact
   rows.  In row $(20,12)$ it searches `16959` local words and recovers exact
   optima for `all`, `floor>=0.8`, `floor>=0.9`, `floor>=0.95`, and top-floor
   `1%`.  It still misses the wider top-floor `5%` and `10%` slack optima by
   about `0.036` and `0.048` bits respectively.
3. `W=0.60`, `S=4` is mostly a sanity check at these sizes: it covers nearly
   the entire row, e.g. `125768/125970` words in $(20,12)$, and therefore
   reproduces the exact frontier but is too broad to be a useful proof model.
4. The tight local-only run beyond exact enumeration remains practical.  For
   rows $(23,14)$ and $(24,15)$ with `W=0.20`, `S=2`, the local balls have
   `13080` and `10941` unique words.  Their local `floor>=0.9` slack optima are
   `0.37599` and `0.29357` bits, with `+8` caps `0.0052392` and `0.0048314`.
   These are not global certificates, but they extend the AB-local high-floor
   pattern one step beyond exact enumeration.

The local optimizer now streams candidates directly into cohort accumulators,
with row-relative local top-floor cohorts built by a first streaming pass when
exact enumeration is disabled.  This allowed the previously aborted broader
larger-row run (`W=0.35`, `S=3`) to complete:

1. Row $(23,14)$: `263657` unique local words out of `817190` possible words.
   The local candidate-minimum optimum is still the AB necklace itself
   (`2.5886` bits, Hamming/weighted distance `0/0`).  The best local
   `floor>=0.9` slack witness has slack `0.37599` bits and is only
   Hamming/weighted distance `4/0.1894` from AB; the `floor>=0.95` slack
   witness is distance `2/0.1305`.
2. Row $(24,15)$: `272678` unique local words out of `1307504` possible words.
   The local candidate-minimum optimum is again the AB necklace (`4.617` bits,
   distance `0/0`).  The best local `floor>=0.9` slack witness has slack
   `0.29357` bits at distance `2/0.08604`; `floor>=0.95` has slack `0.22827`
   bits at distance `2/0.1307`.

This is now the most concrete bridge from exact small-row evidence to a
certified optimizer.  The next proof-facing improvement is not a wider brute
local ball, but a certificate/pruning layer: exploit AB-weighted move cost and
run-profile state to prove that the AB necklace and a small family of local
move types dominate the high-floor candidate-minimum edge, while treating
lower-floor slack improvements as a separate, less dangerous regime.

## Log: AB-Local Move/Run Certificate Probe (2026-06-09)

Implemented `tools/probe_scale_cap_ab_move_certificate.py` to turn the local
optimizer output into a certificate-facing diagnostic.  For each weighted
AB-local ball, it records:

```text
best AB-necklace candidate minimum
best non-AB candidate minimum
AB lead over the best non-AB competitor
best profile-slack witness
coarse move/run signature: H, weighted-cost band, dm, d1, d0
```

where `dm`, `d1`, and `d0` are deltas from the AB necklace in local-minimum
count, maximum one-run, and maximum zero-run.

Reports:

- `working_data/scale_cap_ab_move_certificate_rows_le250k_w035_s3_20260609.md`
- `working_data/scale_cap_ab_move_certificate_rows_23_24_w035_s3_20260609.md`

Main read:

1. The candidate-minimum edge remains AB-dominated in every checked high-floor
   local cohort.  In exact row $(20,12)$ with `W=0.35`, `S=3`,
   `floor>=0.9` has best AB candidate minimum `2.2016` bits versus best non-AB
   `2.1199`, an AB lead of `0.081766` bits.  The best non-AB candidate class
   is a Hamming-`2` move with signature
   `dm=-1, d1=+1, d0=+1`.
2. The same pattern survives beyond exact enumeration.  In row $(23,14)$,
   `floor>=0.9` has AB lead `0.042519` bits; in row $(24,15)$ it has AB lead
   `0.05169` bits.  The best non-AB candidate class is again Hamming `2`,
   small weighted cost, and `dm=-1, d1=+1, d0=+1`.
3. Strict high-floor slack improvements are local but not candidate-edge
   threats.  For $(23,14)$, the `floor>=0.9` slack winner has signature
   `H=4, W<=0.2, dm=+0, d1=+0, d0=+0`; `floor>=0.95` has
   `H=2, W<=0.15, dm=+0, d1=+0, d0=+0`.  For $(24,15)$,
   `floor>=0.9` has `H=2, W<=0.1, dm=+0, d1=+0, d0=+0`.
   Thus the strict high-floor slack channel mostly rearranges the one-run
   profile without changing the coarse run extrema.
4. The large slack regime is visibly separate.  In the all-row cohorts of
   $(23,14)$ and $(24,15)$, best slack comes from Hamming-`6`,
   `W<=0.35` signatures such as `dm=-3, d1=+5, d0=+3`, with much lower floor.
   This supports treating lower-floor slack as a different branch, not as the
   dangerous high-floor candidate-minimum edge.

The next proof-facing target is now sharper: formalize a local move deficit
bound showing that Hamming-`2` non-AB competitors with
`dm=-1, d1=+1, d0=+1` lose candidate-minimum scale against AB by a positive
margin in the high-floor regime, then extend to the small Hamming-`4` /
run-extrema-preserving slack classes.

## Log: Falsifiable AB-Local Deficit Claim (2026-06-09)

Implemented `tools/probe_scale_cap_ab_deficit_claim.py` to turn the move/run
diagnostic into a pass/fail theorem candidate.  For a row, weighted local ball
`B_{S,W}`, and checked cohort $C$, define the candidate-edge deficit:

```math
\Delta_C
= M_{\text{AB}}
- \max\{M(b): b\in B_{S,W}\cap C,\ H(b,\text{AB})>0\},
```

where $M(b)$ is the candidate-minimum bit scale and $M_{\text{AB}}$ is the best
AB-rotation candidate-minimum scale in the same cohort.  The falsifiable
version tested here is:

```text
local ball: W=0.35, S=3
checked cohorts: floor>=0.9, floor>=0.95
candidate claim: Delta_C >= 0.04 bits, unless no non-AB competitor exists
nearest non-AB signature: H=2, W-band <= 0.2, dm=-1, d1=+1, d0=+1
strict slack claim: best slack has H <= 4, W-band <= 0.25, dm=d1=d0=0
```

Reports:

- `working_data/scale_cap_ab_deficit_claim_rows_le250k_w035_s3_margin004_20260609.md`
- `working_data/scale_cap_ab_deficit_claim_rows_23_24_w035_s3_margin004_20260609.md`

Result: all checked rows pass.  The exact-size calibration rows pass with
positive room; the weakest exact-row lead is row $(16,9)$ at `0.053766` bits.
The larger rows are tighter but still pass: row $(23,14)$ has
`floor>=0.9` and `floor>=0.95` lead `0.042519` bits, and row $(24,15)$ has
lead `0.05169` bits in both checked cohorts.

This is intentionally not tautological.  The test suite includes the looser
`floor>=0.8` cohort on row $(8,5)$ as a negative control: the candidate edge
still passes, but the slack separation claim fails because the best slack
witness changes coarse run state.  That is the desired behavior.  The claim is
now sharp enough to falsify on new rows or wider local balls, and narrow enough
to aim at an analytic local-move inequality.

Higher-row test:

- `working_data/scale_cap_ab_deficit_claim_row_27_17_w035_s3_margin004_20260609.md`
- `working_data/scale_cap_ab_deficit_claim_row_32_20_w035_s3_margin004_20260609.md`

The fixed `0.04` bit margin is too strong.  Row $(27,17)$ still passes the
candidate claim narrowly, with lead `0.040323` bits in both `floor>=0.9` and
`floor>=0.95`, but `floor>=0.9` fails the strict slack-separation add-on:
the best slack witness has signature `H=4, W<=0.2, dm=+0, d1=+1, d0=+0`.
Row $(32,20)$ falsifies the fixed-margin candidate claim outright:
`floor>=0.9` and `floor>=0.95` both have AB lead `0.039594` bits.  The
structural part survives, however: the nearest non-AB candidate remains
`H=2, W<=0.1, dm=-1, d1=+1, d0=+1`, and the best strict high-floor slack
witness preserves coarse run state.

The revised theorem target should therefore not assert a row-independent
`0.04` bit gap.  The viable statement is qualitative or row-scaled: inside the
strict high-floor AB-local ball, AB remains the candidate-minimum maximizer,
and the closest competitor is the canonical Hamming-`2` merge/split class
`dm=-1, d1=+1, d0=+1`, with a positive deficit that may decay slowly with row
size.

Follow-up row-scaling probe:

- `working_data/scale_cap_ab_h2_deficit_scaling_rows_27_32_w035_20260609.md`
- `working_data/scale_cap_ab_h2_deficit_scaling_row_80_50_w035_20260609.md`

Implemented `tools/probe_scale_cap_ab_h2_deficit_scaling.py` to isolate the
canonical Hamming-`2` competitor class.  The probe exhausts unique one-swap
AB-local words under a weighted-cost cap, classifies AB rotations by exact
necklace membership, and compares the best non-AB Hamming-`2`
candidate-minimum scale against the best AB rotation in the high-floor cohorts.
The early rows support a row-scaled gap rather than an absolute gap:

```text
row (27,17): lead = 0.040323 bits, lead*n = 1.08872
row (32,20): lead = 0.039594 bits, lead*n = 1.26702
row (80,50): lead = 0.018208 bits, lead*n = 1.45666
```

In all three rows, both `floor>=0.9` and `floor>=0.95` have the same nearest
Hamming-`2` signature, `dm=-1, d1=+1, d0=+1`.  This makes the next theorem
target more concrete: prove a positive Hamming-`2` first-variation deficit,
likely of order $1/n$, and only then ask whether Hamming-`4` and higher
local moves can be reduced to iterated Hamming-`2` losses or excluded by the
high-floor filter.

Longer row-scaling jobs launched from this state:

- `working_data/scale_cap_ab_h2_deficit_scaling_row_1024_640_w035_20260609.md`
- `working_data/scale_cap_ab_h2_deficit_scaling_row_1024_646_w035_20260609.md`
- `working_data/scale_cap_ab_h2_deficit_scaling_row_1024_646_w060_20260609.md`

## Log: Tail Pathway And Secondary Channels (2026-06-07)

The recent pattern is informative: many probes are negative in isolation, but
roughly one in a few exposes a structural constraint.  The useful constraints
are not independent miracle facts.  They line up around one tail-based picture:

```text
high floor / low Haar loss
  -> broad low-rho candidate tail, not a spike
  -> small candidate minimum / small profile slack
  -> integer supplied windows sit too high above that scale
  -> closure budget collapses
```

This is the current best path around Lemma D because it does not require a full
description of parity-word supply.  It only needs enough control of the
dangerous tail.

### Primary Channel: Tail Plus Recurrence

Status: live and most promising.

Key evidence:

- high-floor / low-loss symbolic cohorts have diffuse candidate correction
  load, with top-1 around `0.03` and top-5 around `0.12--0.16`;
- the coupled scale/cap frontier gives only about `2.2--2.4` bits of profile
  slack in dangerous cohorts;
- imposing a `+4` bit gap from candidate scale already drives profile
  correction capacity below about `0.35` of closure;
- supplied integer windows have much larger observed scale gaps and tiny
  actual $\Xi/R$.

This channel should stay as close as possible to the recurrence structure:

```text
candidate coordinate recurrence for rho_j / D
  -> candidate minimum and low-tail counts
  -> floor/loss envelope
  -> profile correction cap
```

The next real risk is certification:

```text
Can candidate-min bits and profile slack be bounded over all
high-floor / low-loss words, not only sampled words?
```

### Secondary Channel A: Lorenz / Majorization

Status: proof-facing support.

The candidate correction Lorenz reports show that high floor suppresses
correction concentration.  Exact small rows show AB as the floor-weighted
Lorenz extremizer for checked products; neighborhood reports show that nearby
positive residuals are small and structured local rearrangements.

This is not a separate route to Collatz.  It is the symbolic inequality engine
that could certify the tail statement:

```text
high floor
  -> bounded Lorenz prefixes / broad low tail
  -> no concentrated correction repair.
```

Useful next move: prove or branch-bound a row-local Lorenz envelope under
floor/loss thresholds, using local AB rearrangements as the proof language.

### Secondary Channel B: Exact Low-Entry Supply

Status: exact but complexity-heavy.

The triangular residue counter remains important because it reaches the
length-`317` low-entry row event without random sampling:

```text
(317,184), B=20: 4 starts
(317,184), B=24: 608 starts
```

This is the only exact supply edge.  It should not be asked to prove the whole
Lemma D replacement at once.  Its best role is narrower:

```text
exact low-entry row supply
  -> add shallow rooted cylinder
  -> add coarse floor/loss or scale/cap bucket
```

If the tail/cap frontier becomes certified, triangular residue counting can
serve as a supply-side compatibility check rather than the main theorem.

### Secondary Channel C: Cylinder Bias

Status: real signal, not standalone.

Raw cylinder residue supply was mostly negative: common-box residue count is
largely explained by incoming one-count, and matched controls remove the easy
story.  Raw symbolic extension tails also did not explain lift cleanly.

But integer-conditioned cylinder data is still useful.  The `317/190`
integer-bias panel shows named integer cylinders with much lower loss than
their symbolic completions in some cohorts, while actual integer $\Xi/R$
remains tiny.  That is combined support for:

```text
integer measure selects some low-loss cylinders,
but correction scale/cap still prevents closure.
```

Use cylinders as a conditioning language for the tail theorem, not as the
primary mechanism.

### Secondary Channel D: Torus / Endpoint Closure

Status: final filter only.

Endpoint return and floor/loss are weakly correlated in broad scans.  Good
endpoint return can still have tiny $\Xi/R$.  The torus closure report for
positive `(317,200)` witnesses has top $\Xi/R \approx 1.78\times10^{-7}$ and
$\Xi-R\approx -0.00749985$.

This supports the closure-budget obstruction, but it does not explain supply.
Use it only after the tail/cap and integer-supply filters identify candidate
classes.

### Current Combined Strategy

The strongest combined route is:

```text
1. Certify symbolic tail/cap frontier:
     high floor / low loss -> small candidate min and small profile slack.

2. Pair with finite minimum/integrality:
     candidate min below B -> no positive nontrivial integral cycle.

3. Use triangular residue / cylinders only to check supplied windows:
     if integer supply reaches dangerous cylinders, cap frontier still kills
     closure unless scale is extremely close to candidate scale.

4. Use torus closure as validation:
     predicted cap failure should match observed tiny Xi/R.
```

This is not a clean proof yet.  But it is a coherent pathway that uses the new
recurrence structure rather than fighting full parity-word complexity head-on.

### Near-Term Probes

1. **Certified scale/cap optimizer.**  Branch-and-bound fixed rows under
   `floor>=F` / `loss<=L`, maximizing candidate minimum and profile slack.
2. **Finite-minimum scan.**  For each dangerous row, determine what candidate
   minimum bound would be enough to rule out nontrivial integral cycles by
   direct finite verification or known lower-bound input.
3. **Cylinder-conditioned scale/cap replay.**  For the named integer-favored
   cylinders, compare symbolic completions and supplied windows against the
   same candidate-min/profile-slack frontier.
4. **Triangular residue plus shallow cylinder.**  Add one shallow cylinder
   state to the exact low-entry counter and see whether compression survives.

Priority remains the first item.  If certification holds, the other channels
become supporting checks.  If certification fails, the program pivots back to
exact supply/integrality.

## Log: Cylinder-Conditioned Scale/Cap Tail Replay (2026-06-07)

Question: had we really explored the conditioned tails?  Partly yes, but not in
the newer scale/cap coordinates.

Prior conditioned-tail evidence:

- `working_data/cylinder_extension_tail_317_184_pilot_seed20260605.md` and
  `working_data/cylinder_extension_tail_317_190_pilot_seed20260605.md` tested
  raw symbolic extension tails inside named two-sided cylinders.  Those runs
  were mostly negative: fixed visible cylinder bits did not by themselves create
  a large low-loss/high-floor tail.
- `working_data/cylinder_residue_supply_h6_named_1k_controls_seed20260605.md`
  tested raw residue supply and matched controls.  That also removed the easy
  cylinder-count explanation.
- `working_data/cylinder_integer_bias_317_190_50k_seed202606063.md` was the
  positive conditioned result: actual integer-supplied samples inside some
  named cylinders had much lower loss and higher floor than symbolic
  completions, while actual integer $\Xi/R$ stayed tiny.

Missing piece: replay those same symbolic cylinder completions in the current
scale/cap variables:

```text
cylinder condition
  -> floor/loss tail
  -> candidate minimum bits
  -> profile slack bits
  -> Xi/R cap after imposed scale gaps
```

Added `tools/probe_cylinder_scale_cap_tail.py` for that replay.  It separates
three populations:

- `raw`: the word is sampled with the cylinder fixed at index `0`;
- `root-min`: the same sample is kept only if the Haar minimum is index `0`;
- `canonical`: after Haar-rooting, the word still has the same incoming and
  outgoing cylinder.

Reports:

- `working_data/cylinder_scale_cap_tail_named_2k_controls_seed20260607.md`
- `working_data/cylinder_scale_cap_tail_317_190_10k_controls_seed20260607.md`
- `working_data/cylinder_scale_cap_tail_317_190_5k_rootvisible_controls_seed20260607.md`

### Broad 2k named/control panel

The first panel used all named H6 cylinders for rows `(317,184)` and
`(317,190)`, with one matched control each.

Result: raw visible-cylinder conditioning is not a clean special tail.  Matched
controls often had comparable or larger `floor>=0.15 & loss<=3` and
`floor>=0.20 & loss<=2.5` rates.  This agrees with the old extension-tail
result: the visible bits alone are not the missing lemma.

But in every dangerous cohort that did appear, the scale/cap obstruction looked
the same as in the unconditioned frontier: candidate minimum near or below unit
scale, profile slack only about `2` to `2.8` bits, and `Xi/R` caps near `0.02`
after an `+8` bit imposed scale gap.

### Focused 10k `(317,190)` replay

The ordinary-control 10k panel gave the cleaner raw rates:

| cylinder | raw `floor>=0.20 & loss<=2.5` |
|---|---:|
| `317/190 loss<=3 top` | `0.0037` |
| matched control | `0.0013` |
| `317/190 all top` | `0.0029` |
| matched control | `0.0030` |
| `317/190 loss<=3 2nd` | `0.0054` |
| matched control | `0.0037` |

The named cylinders are sometimes better, but not uniformly and not by a
proof-sized margin.

For the strongest rooted named cylinder, `317/190 loss<=3 2nd`, the 10k panel
had:

| population | n | `floor>=0.15 & loss<=3` | `floor>=0.20 & loss<=2.5` |
|---|---:|---:|---:|
| raw | `10000` | `0.0325` | `0.0054` |
| root-min/canonical | `324` | `0.1019` | `0.0216` |

So Haar-root conditioning can enrich the dangerous tail.  However the ordinary
matched controls in this seed had zero root-min samples, so they were not a
fair rooted comparison.

### Root-visible control check

The follow-up 5k panel accepted matched controls only if a 500-sample pilot
showed at least `5` root-min hits.  This checks whether the rooted tail is
specific to the named cylinders or mostly a consequence of root visibility.

Key rooted/canonical rates:

| cylinder | root n | `floor>=0.15 & loss<=3` | `floor>=0.20 & loss<=2.5` |
|---|---:|---:|---:|
| `317/190 loss<=3 top` | `677` | `0.0133` | `0` |
| root-visible control | `576` | `0` | `0` |
| `317/190 all top` | `71` | `0` | `0` |
| root-visible control | `79` | `0` | `0` |
| `317/190 loss<=3 2nd` | `181` | `0.0553` | `0.00553` |
| root-visible control | `184` | `0.0815` | `0.0163` |

This is an important negative/clarifying result.  The rooted tail exists, but
it is not uniquely carried by the named integer-favored cylinder.  Root-visible
matched controls can carry at least as much dangerous tail.

The scale/cap obstruction still survives the fair rooted comparison.  For
`floor>=0.20 & loss<=2.5` inside the rooted `317/190 loss<=3 2nd` cohort:

| cylinder | count | candidate min bits | profile slack bits | `Xi/R` cap @ `+8` bits |
|---|---:|---:|---:|---:|
| named | `1` | `-0.359` | `2.31` | `0.0208` |
| root-visible control | `3` | `-0.356/-0.313/-0.313` | `2.256/2.262/2.262` | `0.02006/0.02017/0.02017` |

Interpretation:

```text
visible cylinder bits alone: not enough
Haar-root-visible cylinders: real low-loss/high-floor enrichment
named integer cylinders: useful supply language, not unique symbolic mechanism
scale/cap frontier: still the main obstruction
```

This closes the simple cylinder-conditioned symbolic-tail channel as a
standalone route.  It does not close the conditioned-tail program.  The better
reframe is:

```text
integer supply selects root-visible cylinder classes
  -> some root-visible classes support dangerous floor/loss tails
  -> scale/cap forces candidate minimum near unit scale and Xi/R cap collapse
```

Next implication: do not spend much effort on parity-word-specific structure of
the named cylinders.  If using cylinders, condition on root visibility plus
scale/cap buckets, and use them as empirical supply strata.  The proof-facing
work should stay close to the recurrence-backed scale/cap frontier and a
finite-minimum/integrality cutoff.

## Log: Session Report Coverage Audit (2026-06-08)

Purpose: ensure the recent working reports from this chat session are promoted
into the written research trail.  No new computation was run for this audit;
this is a documentation checkpoint over the saved `working_data/` reports.

Coverage status: the detailed log sections above now cover all reports from the
entry-scale / residue / correction-budget / conditioned-tail sequence.

| thread | reports | documented read |
|---|---|---|
| Non-D lemma audit | `working_data/trajectory_structure_classification_lemma_a_b_audit_20260607.md` | Lemma A row supply still matches near-critical large-deviation slope; conditional $m$ supply remains mostly fixed-row-like; high floor is the low-Haar-loss tail. |
| Exact entry-scale counter | `working_data/entry_scale_counter_12_7_exact_seedless_20260607.md`; `working_data/entry_scale_counter_20_12_exact_seedless_20260607.md`; `working_data/entry_scale_counter_20_12_cyl00111_exact_seedless_20260607.md` | Small-row exact counts validate the event definition and show entry cap, rooted cylinder, and Haar-loss filters compose cleanly. |
| Start-trie state growth | `working_data/entry_trie_state_growth_20_12_seedless_20260607.md`; `working_data/entry_trie_state_growth_24_14_seedless_20260607.md`; `working_data/entry_trie_state_growth_317_184_smallcaps_seedless_20260607.md` | The trie matches exact small rows and compresses when cap bits approach row length, but it is weak in the active `B << n` length-317 regime. |
| Suffix residue basis | `working_data/residue_basis_state_growth_20_12_seedless_20260607.md` | Correct but not compressive: peak states equal the full fixed-row count after safe pruning is removed. |
| Triangular residue bits | `working_data/triangular_residue_state_growth_20_12_seedless_20260607.md`; `working_data/triangular_residue_state_growth_24_14_seedless_20260607.md`; `working_data/triangular_residue_state_growth_317_184_smallcaps_seedless_20260607.md`; `working_data/triangular_residue_state_growth_317_184_midcaps_seedless_20260607.md` | First exact counter to reach `(317,184)` low-entry supply: cap bits `20` gives `4` starts and cap bits `24` gives `608` starts.  This remains the live exact supply edge. |
| Symbolic correction-distribution refresh | `working_data/symbolic_floor_correction_frontier_317_184_20k_seed20260607.md`; `working_data/symbolic_floor_correction_frontier_317_190_20k_seed20260607.md`; `working_data/symbolic_floor_correction_frontier_317_200_20k_seed20260607.md`; `working_data/symbolic_floor_correction_frontier_401_252_20k_seed20260607.md` | High-floor / low-loss symbolic cohorts have diffuse candidate correction load, with top-1 around `0.03--0.04` and top-5 around `0.12--0.18`; total candidate $\Xi/R$ is identically `1`, so the useful statement is distributional. |
| Coupled scale/cap frontier | `working_data/symbolic_scale_cap_frontier_317_184_20k_seed20260607.md`; `working_data/symbolic_scale_cap_frontier_317_190_20k_seed20260607.md`; `working_data/symbolic_scale_cap_frontier_317_200_20k_seed20260607.md`; `working_data/symbolic_scale_cap_frontier_401_252_20k_seed20260607.md` | Dangerous `floor>=0.2 & loss<=2.5` cohorts have only about `2.2--2.4` bits of profile slack; an imposed `+8` bit scale gap drives the profile correction cap to about `0.02` of closure. |
| Exact scale/cap baseline | `working_data/scale_cap_exact_frontier_rows_le250k_20260608.md`; `working_data/scale_cap_exact_frontier_high_floor_rows_le250k_20260608.md`; `working_data/scale_cap_exact_frontier_relative_rows_le250k_20260608.md` | Exhaustive rows up to `125970` words show fixed `floor>=0.2` is not selective at small row, but high-floor and row-relative top-floor cohorts sharply reduce profile slack; in row $(20,12)$, `floor>=0.9` leaves only `0.21261` profile slack bits and cap at `+8` bits about `0.0047354`. |
| Exact scale/cap AB witness audit | `working_data/scale_cap_ab_witness_audit_rows_le250k_20260608.md` | High-floor Pareto witnesses in exact rows are cyclically AB-local: for $(20,12)$, `floor>=0.9` has only the AB necklace and one Hamming-`2`, weighted-cost `0.13239` rearrangement; larger profile slack appears only after lowering floor and changing run profile. |
| Weighted AB-local optimizer | `working_data/scale_cap_ab_local_optimizer_rows_le250k_w020_s2_20260608.md`; `working_data/scale_cap_ab_local_optimizer_rows_le250k_w035_s3_20260608.md`; `working_data/scale_cap_ab_local_optimizer_rows_le250k_w060_s4_20260608.md`; `working_data/scale_cap_ab_local_optimizer_rows_23_24_w020_s2_noexact_20260608.md`; `working_data/scale_cap_ab_local_optimizer_rows_23_24_w035_s3_stream_noexact_20260608.md` | A tight weighted AB ball (`W=0.20`, `S=2`) already recovers exact strict high-floor optima; an intermediate ball (`W=0.35`, `S=3`) recovers the exact `floor>=0.8` edge in checked rows while remaining much smaller than full enumeration.  Streaming makes the same intermediate ball practical on rows $(23,14)$ and $(24,15)$; in both, the local candidate-minimum optimum remains the AB necklace while high-floor slack improvements stay at Hamming distance `2--4` from AB. |
| AB-local move/run certificate | `working_data/scale_cap_ab_move_certificate_rows_le250k_w035_s3_20260609.md`; `working_data/scale_cap_ab_move_certificate_rows_23_24_w035_s3_20260609.md` | High-floor candidate-minimum optima are AB-dominated in checked local balls.  The best non-AB candidate class is Hamming `2` with `dm=-1, d1=+1, d0=+1`; strict high-floor slack winners instead preserve coarse run extrema, while all-row slack uses larger run-drift signatures. |
| AB-local deficit claim | `working_data/scale_cap_ab_deficit_claim_rows_le250k_w035_s3_margin004_20260609.md`; `working_data/scale_cap_ab_deficit_claim_rows_23_24_w035_s3_margin004_20260609.md`; `working_data/scale_cap_ab_deficit_claim_row_27_17_w035_s3_margin004_20260609.md`; `working_data/scale_cap_ab_deficit_claim_row_32_20_w035_s3_margin004_20260609.md` | The strict-high-floor fixed `0.04` bit margin passes through rows $(23,14)$ and $(24,15)$, narrowly passes row $(27,17)$, and is falsified at row $(32,20)$ with lead `0.039594`.  The structural statement survives: AB remains the candidate-minimum winner in checked cohorts, and the nearest non-AB candidate has Hamming-`2` `dm=-1, d1=+1, d0=+1` signature. |
| Cylinder-conditioned scale/cap replay | `working_data/cylinder_scale_cap_tail_named_2k_controls_seed20260607.md`; `working_data/cylinder_scale_cap_tail_317_190_10k_controls_seed20260607.md`; `working_data/cylinder_scale_cap_tail_317_190_5k_rootvisible_controls_seed20260607.md` | Visible named cylinder bits are not a standalone symbolic-tail mechanism.  Haar-root-visible cylinders do enrich the dangerous tail, but root-visible controls can match or exceed named cylinders.  Scale/cap collapse survives the fair rooted comparison. |

Current consolidated direction after these reports:

```text
candidate-coordinate recurrence
  -> certify high-floor / low-loss candidate-min and profile-slack envelope
  -> apply finite minimum / integrality cutoff
  -> use triangular residue and root-visible cylinders as supply strata
```

This supersedes the earlier narrower question "do named integer-favored
cylinders suppress the symbolic tail?"  The better question is whether the
tail/cap envelope can be certified independently of the full parity-word
supply complexity, and then checked against exact or sampled integer-supply
strata.
