# Trajectory Structure Supply

This note starts a separate research thread for integer trajectory-window
supply.  It is adjacent to the Hercher-style cycle-bound program, but the
primary object is different: finite integer trajectory windows, classified by
the structural conditions they satisfy before any cyclic closure is imposed.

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

The clean model is:

```text
1. Near-critical row supply decays with the parity large-deviation cost.
2. Conditional supplied m is near the random fixed-row cyclic run baseline.
3. AB/high-floor placement is an additional tail, not explained by m alone.
4. Good return or cycle closure is a further endpoint tail.
```

This makes the Hercher-adjacent bounding direction more precise.  Hercher-style
cycle bounds need to control symbolic cycle candidates.  This thread asks
whether integer-supplied candidates capable of reaching those symbolic danger
zones are already suppressed by a product of elementary tails.

## Tools and Data

Primary tool:

- `tools/trajectory_structure_classifier.py`

Supporting probes:

- `tools/run_adversarial_trace_grid.py`
- `tools/beam_mass_supply_search.py`
- `tools/probe_job_queue.py`
- `tools/supply_floor_trend.py`

Current local reports and CSVs:

- `working_data/trajectory_structure_classification_mtail_current.md`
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
