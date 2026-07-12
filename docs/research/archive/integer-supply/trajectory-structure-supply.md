# Trajectory Structure Supply

This note starts a separate research thread for integer trajectory-window
supply.  It is adjacent to the Hercher-style cycle-bound program, but the
primary object is different: finite integer trajectory windows, classified by
the structural conditions they satisfy before any cyclic closure is imposed.

Focused follow-up: `integer-tree-cylinder-program.md` now records the active
Haar-rooted two-sided cylinder direction that grew out of these broad supply
surveys.  Keep this file as the broad row / $m$ / floor / return factorization;
put cylinder-lift theorem work in the companion note.

**Working-note convention:** Treat this file as an append-style research log.
New results should usually be added as dated or titled sections near the end,
with rough interpretations preserved.  Polish, consolidation, and proof-level
rewrites can happen later after the search direction stabilizes.

## Question

For a concrete integer trajectory window of length $n$, odd count $u$, local
minimum count $m$, and endpoint pair $(x_0,x_n)$, can we factor the supply of
cycle-dangerous candidates into simple, testable layers?

The current working factorization is:

```text
integer trajectory-window supply
  = survival to length n
  x row event: odd count u
  x run event: local-minimum count m
  x placement event: AB floor / cascade mass profile
  x endpoint event: near return / closure quality.
```

The useful feature of this factorization is that each layer has a plausible
null model.  The row event has a Bernoulli large-deviation cost; the run event
has an exact fixed-row cyclic run-count distribution; the placement and endpoint
events can then be studied as conditional tails rather than as one opaque
integer-supply obstruction.

## Row Supply

The overnight `mtail_*` probes sampled broad integer seed windows and recorded
matched trajectory windows by row and local-minimum band.  The observed
positive-row match rate fits:

```text
log(match/seed) = 2.999 - 0.03530 n,
half-life about 19.6 rows.
```

For the near-critical rows studied here, $u/n \approx 0.63$, and the Bernoulli
row cost is

```math
D(u/n \,\|\, 1/2)
  = p\log(2p) + (1-p)\log(2(1-p))
  \approx 0.034.
```

This is very close to the observed slope.  Survival does decline with $n$, but
much more slowly than exact-row supply.  The first-order supply loss therefore
appears to be the exact row event:

```text
P(\text{window has } u \approx 0.63 n \text{ odd steps})
  \sim \exp(-0.034 n) / \sqrt{n}.
```

This is not yet proof-grade for actual trajectory windows, but it is a clean
candidate mechanism and it matches the current data better than a more complex
modular or cascade-first explanation.

## Local-Minimum Supply

Conditional on a fixed row $(n,u)$, the baseline model for cyclic local minima
is the number of one-runs in a circular binary word.  For $1 \le k \le
\min(u,n-u)$,

```math
P(M=k \mid n,u)
  = \frac{n}{k}
    \frac{\binom{u-1}{k-1}\binom{n-u-1}{k-1}}{\binom{n}{u}}.
```

The expected one-run count is approximately

```math
E[M \mid n,u] = \frac{u(n-u)}{n}.
```

The `trajectory_structure_classifier` compares observed supplied bands against
this fixed-row baseline.  In the low and mid rows, the observed highest
nonempty $m$-band shares track the random fixed-row baseline closely.  For
example:

| row | highest nonempty $m$ band | observed share | random fixed-row share |
|---:|---:|---:|---:|
| $(149,94)$ | $40$-$49$ | $0.053$ | $0.052$ |
| $(233,147)$ | $60$-$69$ | $0.077$ | $0.078$ |
| $(317,200)$ | $80$-$99$ | $0.083$ | $0.093$ |
| $(340,214)$ | $80$-$89$ | $0.494$ | $0.495$ |
| $(360,227)$ | $90$-$99$ | $0.117$ | $0.110$ |

The current read is therefore:

```text
integer supply does not appear to create AB-like m structure;
conditional on row supply, m is mostly random-fixed-row typical.
```

This matters because AB/high-floor symbolic words require much higher
alternation.  For $(317,200)$:

```text
random fixed-row E[M]  ~= 73.8
observed avg m        ~= 73.1
AB m                  = 117
```

Thus the AB word is not just a high-floor word; it is also deep in the
high-alternation tail relative to supplied fixed-row windows.

## Partial Combinatorial Model

Assume, as a working model, that the supplied row data continue to behave like
uniform fixed-row parity words after the exact row event is imposed.  Write

```math
p = u/n,\qquad q = 1-p,\qquad \alpha = m/n.
```

Using Stirling's formula in the cyclic run-count expression gives the fixed-row
large-deviation rate

```math
I_m(p,\alpha)
  = H(p)
    - pH(\alpha/p)
    - qH(\alpha/q),
```

where $H(t) = -t\log t - (1-t)\log(1-t)$.  The rate vanishes at the typical
value

```math
\alpha_{\text{typ}} = pq.
```

For the near-critical density $p \approx 0.63$, this gives

```text
typical m/n  ~= 0.233,
AB m/n       = 1-p ~= 0.369.
```

The current rows therefore separate into two very different combinatorial
questions:

```text
moderately high m, e.g. 0.70 * m_AB:
  I_m ~= 0.006 per row;

AB-level alternation, m = m_AB:
  I_m ~= 0.23 per row.
```

Representative output from `tools/trajectory_combinatorial_model.py`:

| row | row cost | $0.70m_{\text{AB}}$ cost | AB-$m$ cost | row + AB-$m$ |
|---:|---:|---:|---:|---:|
| $(149,94)$ | $0.03466$ | $0.00609$ | $0.23039$ | $0.26504$ |
| $(233,147)$ | $0.03467$ | $0.00608$ | $0.23034$ | $0.26501$ |
| $(317,200)$ | $0.03468$ | $0.00608$ | $0.23031$ | $0.26499$ |
| $(401,252)$ | $0.03336$ | $0.00658$ | $0.23472$ | $0.26808$ |
| $(485,305)$ | $0.03359$ | $0.00649$ | $0.23394$ | $0.26753$ |

This explains why the overnight probes could find $m \approx 100$ near
$n \approx 400$: that is only a moderate fixed-row run tail.  It also explains
why AB-like alternation is a much stronger target: at $n=317$, the crude
row-plus-AB-$m$ scale is about

```text
exp(-317 * 0.26499) ~= 3.3e-37,
```

before imposing placement or endpoint closure.  This number should not be read
as an actual trajectory probability, but it identifies the magnitude of the
symbolic high-alternation tail.

The important correction is:

```text
high m alone is not the limiting mechanism;
AB-like m, or high m with AB-like placement, is the limiting mechanism.
```

Thus the next viable proof target should not be "integer trajectories cannot
supply high m."  The data already show they can supply moderately high $m$.
The sharper target is:

```text
integer-supplied near-critical rows remain close to fixed-row random run
statistics, while AB/high-floor words require a much smaller fixed-row tail and
additional placement alignment.
```

## Placement and Return

The high-$m$ tail exists in the current samples but does not by itself produce
dangerous candidates.  Around $n \approx 400$, supplied $m=100$-$109$ windows
appear, but with weak AB floor and weak or negative return:

| row | $m$ band | top floor | top $Q$ bits |
|---:|---:|---:|---:|
| $(401,252)$ | $100$-$109$ | $0.051$ | $-1.007$ |
| $(402,253)$ | $100$-$109$ | $0.097$ | $-0.009$ |
| $(410,258)$ | $100$-$109$ | $0.052$ | $-0.155$ |
| $(420,264)$ | $100$-$109$ | $0.074$ | $-0.977$ |
| $(430,270)$ | $100$-$109$ | $0.045$ | $-1.665$ |

So forcing or finding higher $m$ is not sufficient.  The cycle-dangerous class
would need all of:

```text
near-critical row supply
  + high local-minimum count
  + favorable AB/cascade mass placement
  + good endpoint return / closure.
```

The current data mostly finds only one or two of these layers at once.

## Current Model

The refined working model is:

```text
1. Near-critical row supply decays with the parity large-deviation cost
   D(u/n || 1/2).
2. Conditional supplied m is near the random fixed-row cyclic run baseline.
3. Moderately high m is not very expensive; AB-like alternation is.
4. AB/high-floor placement is an additional tail, not explained by m alone.
5. Good return or cycle closure is a further endpoint tail.
```

This makes the Hercher-adjacent bounding direction more precise.  Hercher-style
cycle bounds need to control symbolic cycle candidates.  This thread asks
whether integer-supplied candidates capable of reaching those symbolic danger
zones are already suppressed by a product of elementary tails.

The most important correction from the first combinatorial pass is:

```text
do not try to prove that integer trajectories cannot supply high m;
try to prove that supplied near-critical rows remain random-like in m,
while AB/high-floor danger requires a much smaller placement-aligned tail.
```

In other words, the likely limiting object is not $m$ alone.  It is the joint
event:

```text
near-critical row
  + AB-like or placement-aligned alternation
  + favorable cascade floor
  + endpoint return.
```

The next data pass should therefore test the model in two ways:

```text
row-density sweep:
  observed match-rate slope should track D(u/n || 1/2);

m-band sweep inside fixed rows:
  observed band shares should track the cyclic run-count law until placement or
  return conditioning is imposed.
```

## Tools and Data

Primary tool:

- `tools/trajectory_structure_classifier.py`
- `tools/trajectory_combinatorial_model.py`

Supporting probes:

- `tools/run_adversarial_trace_grid.py`
- `tools/beam_mass_supply_search.py`
- `tools/probe_job_queue.py`
- `tools/supply_floor_trend.py`

Current local reports and CSVs:

- `working_data/trajectory_structure_classification_mtail_current.md`
- `working_data/trajectory_combinatorial_model_current.md`
- `working_data/mtail_low_mid_deep_2p5m_seed20260603.csv`
- `working_data/mtail_transition_2p5m_seed20260603.csv`
- `working_data/mtail_boundary_high_3m_seed20260603.csv`

These working-data files are local research outputs, not committed datasets.

## Next Probes

The next round should test whether the factorization is stable:

1. Vary row density $u/n$ to confirm the observed slope tracks
   $D(u/n \,\|\, 1/2)$.
2. Sample fixed rows with narrower $m$ bands and compare observed band shares
   against the exact cyclic run-count model.
3. Within each $m$ band, measure AB floor, weighted loss, deficit area, and
   early mass share to test whether placement is independent of $m$ or
   negatively correlated with high return.
4. Add endpoint conditioning (`Q > 0`, then stronger return thresholds) and
   measure how it changes the $m$ and placement distributions.

The immediate proof-style target is modest:

```text
show that supplied near-critical windows follow the row large-deviation law,
and that their local-minimum distribution remains close to the fixed-row random
run-count law.
```

If that survives broader testing, the remaining cycle-dangerous class is a much
smaller conditional tail.

## Log: Symbolic Floor Structure Pilot

Pilot tool: `tools/probe_symbolic_floor_structure.py`.

A first random fixed-row symbolic sample on $(317,200)$ with 5,000 words gives:

| cohort | count | floor q50/q90/top | $m$ q50/q90/top | loss q50/q90/top | deficit q50/q90/top | share32 q50/q90/top |
|---|---:|---:|---:|---:|---:|---:|
| all | 5000 | $0.076/0.131/0.280$ | $74/79/87$ | $3.718/4.542/5.450$ | $0.459/0.477/0.484$ | $0.460/0.722/0.989$ |
| floor $\ge 0.15$ | 254 | $0.166/0.200/0.280$ | $75/81/86$ | $2.589/2.706/2.736$ | $0.409/0.436/0.457$ | $0.243/0.376/0.492$ |
| floor $\ge 0.25$ | 3 | $0.254/0.280/0.280$ | $78/81/81$ | $1.979/1.987/1.987$ | $0.367/0.385/0.385$ | $0.171/0.237/0.237$ |

Initial interpretation:

```text
high symbolic floor did not require AB-level m in this pilot;
it mainly selected lower weighted loss, lower deficit area, and lower early
mass concentration.
```

This supports the correction that $m$ alone is not the limiting coordinate.
The likely symbolic lemma must relate high floor to a placement/mass tail, with
AB-level alternation as an extreme but not necessary case.

Follow-up queued:

- `symbolic-floor-317-100k`, writing
  `working_data/symbolic_floor_structure_317_200_100k_seed20260604.md`.

## Log: Placement-Tail Pilot

The first placement-tail sample on $(317,200)$ with 10,000 random fixed-row
words compared floor thresholds against direct placement thresholds:

| cohort | count | floor q50/q90/top | $m$ q50/q90/top | loss q50/q90/top | deficit q50/q90/top | share32 q50/q90/top |
|---|---:|---:|---:|---:|---:|---:|
| all | 10000 | $0.077/0.132/0.316$ | $74/79/91$ | $3.707/4.519/5.513$ | $0.458/0.477/0.484$ | $0.462/0.727/0.994$ |
| floor $\ge 0.25$ | 8 | $0.275/0.294/0.316$ | $78/82/83$ | $1.907/1.965/1.987$ | $0.357/0.382/0.396$ | $0.230/0.240/0.311$ |
| loss $\le 2$ | 8 | $0.275/0.294/0.316$ | $78/82/83$ | $1.907/1.965/1.987$ | $0.357/0.382/0.396$ | $0.230/0.240/0.311$ |
| deficit $\le 0.38$ | 44 | $0.208/0.267/0.316$ | $76/83/85$ | $2.286/2.534/2.644$ | $0.372/0.379/0.380$ | $0.279/0.392/0.451$ |
| share32 $\le 0.30$ | 1679 | $0.121/0.175/0.316$ | $75/80/91$ | $3.047/3.523/3.841$ | $0.444/0.467/0.482$ | $0.248/0.291/0.300$ |

In this small sample, `loss <= 2` selected exactly the same rare cohort as
`floor >= 0.25`.  This is not surprising because weighted loss is closely
related to the minimum reciprocal-prefix weight, but it is useful: it suggests
that a placement-tail classifier should begin with weighted loss, then use
deficit area and early-share metrics to describe how that low-loss placement is
achieved.

Follow-up queued:

- `symbolic-floor-401-75k`, writing
  `working_data/symbolic_floor_structure_401_252_75k_seed20260604.md`.
- `symbolic-placement-317-100k`, writing
  `working_data/symbolic_placement_tail_317_200_100k_seed20260604.md`.
