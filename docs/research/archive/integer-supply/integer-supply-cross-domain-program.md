# Integer Supply Cross-Domain Program

This note tracks the research thread that uses actual integer trajectory
supply as the outer filter, then scores supplied words across several
coordinate systems:

- AB floor / reciprocal-prefix mass;
- Hercher local-minimum affine quantities;
- $\rho$ / Haar / dyadic cascade quantities;
- endpoint return quality and reverse-tree supply;
- modular color data as weak context.

It was split from `../hercher/hercher-local-minimum-affine-program.md` because the work
has become a related but broader search program rather than a purely
Hercher-affine note.

## Framing

The main question is:

```text
Among words actually supplied by positive integer trajectories,
how high can the AB floor remain after also demanding near-critical row
density and useful endpoint return?
```

This differs from exact cyclic admissibility.  There are two filters:

1. exact cyclic integer admissibility, meaning $D(n,u)\mid\rho(b)$ for the
   rooted cyclic numerator, together with positivity;
2. integer-realized trajectory supply, meaning a word appears as a positive
   above-floor window in an actual integer orbit, with endpoint return quality
   recorded but without requiring cyclic closure.

The first filter is too sparse in the checked positive rows to guide broad
search directly.  The second gives observable integer-native data, but it is
not yet a theorem about hypothetical cycles.

## Initial AB-Floor Contrast

Partial cokernel absorption did not beat the high-floor frontier:

```text
row (18,11): floor >= 0.90 has 15 words and no gcd absorption;
row (20,12): floor >= 0.90 has 2 words, one with gcd 5;
row (24,15): floor >= 0.90 has 19 words, two with gcd 13.
```

Large-factor words often have lower floor, but the Pareto frontier still
contains high-floor words.  Thus partial divisibility does not by itself beat
the AB worst floor.

Rescoring saved positive above-floor near-return windows gave:

```text
row (65,41):   best realized floor ratio 0.598;
row (149,94):  best realized floor ratio 0.354;
row (233,147): best realized floor ratio 0.315;
row (317,200): best realized floor ratio 0.187.
```

These are far below the AB-controlled top fixed-row frontier.  The traced
integer windows have local-minimum counts in the Hercher range and bounded run
statistics, but their rational AB floor is strongly suppressed.

The Hercher coordinate profiles showed the same direction:

```text
row (65,41):   m median 16,    actual load about 0.40, floor median 0.55;
row (149,94):  m median 35,    actual load about 0.13--0.18, floor median 0.17--0.25;
row (233,147): m median 54--58, actual load about 0.10--0.17, floor median 0.13--0.23;
row (317,200): m median 73--75, actual load about 0.04--0.07, floor median 0.06--0.10.
```

This suggested a possible lever:

```text
positive traced integer trajectory supply
  => suppressed AB-floor ratio among realized above-floor windows
  => possible improvement over the unrestricted AB worst floor.
```

The missing theorem would need to show that positive local-minimum
trajectories with large $m$ cannot sustain near-AB floor under constraints a
cycle would inherit: reciprocal load, local-minimum ordering, block
congruences, scale lower bounds, or reverse-tree compatibility.

## Adversarial Trace Probe

The first adversarial tool is `tools/adversarial_trace_floor.py`.  It scans
actual accelerated integer trajectories, targets fixed rows, keeps the highest
AB-floor above-floor windows, and reports Hercher/local-minimum fields beside
modular color diagnostics.

A small pilot over sampled 18--22 bit seeds gave:

```text
row (65,41):  traced q90 floor 0.480, top floor 0.618;
row (149,94): sparse supply at this scale, top floor 0.139.
```

A conditioned pilot over sampled 20--24 bit seeds on row $(65,41)$ suggested
that local-minimum count is worth tracking adversarially:

```text
unfiltered: q90 floor 0.475, top floor 0.591, matched 224;
m >= 18:    q90 floor 0.475, top floor 0.582, matched 42;
m >= 20:    q90 floor 0.538, top floor 0.538, matched 5.
```

The signal was not monotone enough to read as a law, but high-$m$ supply
collapse is exactly the kind of integer-trace scarcity a Hercher-facing bound
would need to quantify.

## Broad Random Supply Shape

High-row random probes sharpened the likely supply mechanism.  Sampling 40--56
bit seeds with floor `2^30` and length near `317` produced long enough
above-floor traces, but no exact near-critical rows:

```text
length 316: 70 eligible traces, supplied u range 175--198, target u=199 absent;
length 317: 69 eligible traces, supplied u range 176--199, target u=200 absent;
length 318: 68 eligible traces, supplied u range 177--200, target u=201 absent.
```

Relaxing the odd count below the critical row gives supply, but the AB floor is
low and endpoint return quality is poor:

```text
row (316,197): matched 21, q90/top floor 0.203, top return_bits -3.65;
row (316,198): matched 6,  q90/top floor 0.065, top return_bits -1.82;
row (317,198): matched 8,  q90/top floor 0.050, top return_bits -3.01;
row (317,199): matched 18, q90/top floor 0.044, top return_bits -1.01;
row (318,199): matched 6,  q90/top floor 0.062, top return_bits -2.33.
```

A same-pool bridge scan over 32--56 bit seeds with floor `2^20` made the
falloff explicit:

```text
row (149,94):  matched 6011, q90 floor 0.239, top floor 0.400;
row (233,147): matched 213,  q90 floor 0.174, top floor 0.188;
row (317,200): matched 8,    q90 floor 0.083, top floor 0.083.
```

A permissive length-400 scan over 56--72 bit seeds with floor `2^16` supplied
only adjacent lower-density windows:

```text
row (400,251): matched 18, q90 floor 0.076, top floor 0.078, top return_bits -1.81;
row (400,252): matched 0;
row (401,252): matched 0;
row (401,253): matched 0;
row (402,253): matched 1,  top floor 0.053, top return_bits -0.009;
row (402,254): matched 0.
```

The broad random evidence is therefore more specific than "high rows are
rare."  The near-critical odd-density rows are scarce, and the supplied
neighboring rows already have weak return and low floor.

## Reverse-Tree And Tailored Search

A pressure-aware reverse-tree beam supports the supply diagnosis.  With random
terminals, even a wider beam toward rows $(317,200)$ and $(318,201)$ died
before the target depth: the best retained path at depth 296 had odd pressure
`1.0`, meaning every remaining branch would need to be odd.

But when the same reverse beam was seeded with the endpoint of an actual
forward traced $(317,200)$ window, it recovered exact row hits with return
quality `7.584` bits and near-zero scale drift:

```text
terminal 181538563715 -> depth 317, u=200, Q bits 7.584.
```

This separates two issues:

```text
reverse-tree feasibility from a good terminal: yes;
random terminal supply of good near-critical rows: currently no;
forward traced supply of such terminals: sparse but nonempty at length 317.
```

The first forward-terminal tailored probe uses this bridge.  It scans forward
integer traces for exact row candidates, keeps their right endpoints as
reverse terminals, and runs the pressure-aware reverse beam at the same target
depth.  On row $(317,200)$:

```text
seed 20260603, 48--64 bit / 120k samples:
  forward candidates 1, terminals 1, supplied/recovered hits 296;
  best supplied floor 0.068, best reverse-neighborhood floor 0.077.

seed 20260605, 48--72 bit / 200k samples:
  forward candidates 1, terminals 1, supplied/recovered hits 1;
  best supplied floor 0.122, reverse beam did not improve it.

seed 20270603, 48--64 bit / 120k samples:
  forward candidates 3, terminals 3, supplied/recovered hits 12;
  best supplied floor 0.173, best reverse-neighborhood floor 0.176.

replay of the saved 20270603 forward terminals with reverse beam 32768:
  supplied/recovered hits 12;
  best reverse-neighborhood floor still 0.176.
```

This is positive for workflow but still negative for the bound lever.  The
tailored reverse expansion can recover small neighborhoods around supplied
terminals and sometimes improves the floor slightly, but the best row
$(317,200)$ value in these runs remains about `0.176`.

The practical tooling improvement is `tools/tailored_trace_reverse_probe.py`:
it can save expensive forward terminal supply with `--forward-csv` and replay
reverse variants using `--replay-forward-csv`.

## Cross-Domain Survey

The current dashboard tool is `tools/supply_cross_domain_survey.py`.  It reads
saved forward terminal words and scores them across:

- AB floor;
- weighted reciprocal-prefix recovery / mass timing;
- cyclic $\rho$ minimum and spread;
- Hercher local-minimum affine quantities;
- modular shares where available;
- dyadic $\rho$-cascade address proxies where orientation is valid.

The first survey scores the saved $(317,200)$ supplied terminals against AB
and 1000 random fixed-row swap samples in the same row:

```text
AB:
  floor 1.000, weighted loss 0.000, deficit area 0.000,
  share32 0.107, min-rho bits 322.6, m 117.

random fixed-row sample:
  floor q50/q90/top 0.114/0.194/0.345,
  weighted loss q50/q90/top 3.134/3.950/4.980,
  deficit area q50/q90/top 0.440/0.467/0.481,
  share32 q50/q90/top 0.373/0.608/0.875,
  min-rho bits q50/top 319.5/321.1,
  m q50/top 92/101.

integer-supplied terminals:
  floor q50/q90/top 0.065/0.173/0.173,
  weighted loss q50/q90/top 3.934/4.706/4.706,
  deficit area q50/q90/top 0.465/0.482/0.482,
  share32 q50/q90/top 0.412/0.588/0.588,
  min-rho bits q50/top 318.7/320.1,
  m q50/top 69/78.
```

This is the clearest cross-domain shape so far.  The supplied words are not
high-floor outliers relative to a crude random fixed-row baseline.  They sit
below the random high-floor tail, with high weighted loss and high AB-prefix
deficit.  In $\rho$/cascade language, integer supply is currently selecting a
thin return-conditioned slice whose reciprocal-prefix mass is poorly placed
compared with AB, and whose cyclic $\rho$ extrema are also below the random upper
tail.

## Supplied AB-Floor Trend

The current saved grid and tailored-search data can be aggregated by
`tools/supply_floor_trend.py`.  The best observed supplied floors by row are:

```text
row (65,41):   top 0.591, Q bits 6.439;
row (149,94):  top 0.400, Q bits 6.730;
row (233,147): top 0.188, Q bits 7.095;
row (317,200): top 0.176, Q bits 7.584;
row (400,251): top 0.078, Q bits -1.813;
row (402,253): top 0.053, Q bits -0.009.
```

A crude log-linear fit over all current best rows gives:

```text
log(top) = -0.028 - 0.00725 n,
half-life about 95.6 rows.
```

Restricting to rows with positive or unknown return quality gives the less
steep provisional fit:

```text
log(top) = -0.214 - 0.00522 n,
half-life about 132.7 rows.
```

This trendline is not proof-grade.  The data are produced by heterogeneous
search settings, and the positive-return fit has only four strong points.
Still, it is an attractive target: if best integer-supplied AB floor decays
with row length even roughly exponentially, then a Hercher-style cycle-length
bound could aim for an explicit supplied-floor ceiling rather than trying to
classify all symbolic fixed-row words.

## Current Read

The current data shape is:

```text
integer supply as outer filter
  -> near-critical row supply is sparse;
  -> supplied words have poor reciprocal-prefix mass placement;
  -> AB floor remains far below the symbolic frontier;
  -> reverse feasibility exists from good terminals;
  -> broader reverse beams do not raise the ceiling;
  -> modular/color context is weakly descriptive, not yet explanatory.
```

The next attractive search direction is not another wider global reverse beam.
It is:

```text
1. build larger and more diverse forward terminal supply;
2. score supplied words across the cross-domain dashboard;
3. search anchored local neighborhoods around supplied words/terminals;
4. preferentially target candidates with better weighted mass placement,
   not just exact row and endpoint return.
```

The immediate mass-placement mechanism experiment is:

```text
for each supplied terminal cohort and row:
  compare supplied words, random fixed-row words, and high-floor symbolic words
  by:
    - AB floor;
    - weighted loss and AB-prefix deficit area;
    - early reciprocal-mass shares;
    - cyclic rho minimum/spread;
    - Hercher load, local-minimum count, and effective block ratio;
  then test whether raising AB floor requires moving into a mass-placement
  tail that integer supply systematically undersupplies.
```

The hard mechanism question is whether this mass-placement deficit is caused
by trajectory survival/return constraints, local-minimum positivity/order
constraints, or a residue/modular compatibility layer.  Current data favors
survival/return-conditioned mass placement over modularity.

## Background Probe Queue

Longer probes can be launched through `tools/probe_job_queue.py`.  The queue is
SQLite-backed, writes logs under `working_data/probe_job_logs/`, and is intended
for set-and-forget overnight runs:

```bash
uv run python tools/probe_job_queue.py submit \
  --name beam-317-200 \
  --cmd "uv run python tools/beam_mass_supply_search.py --row 317,200 --rounds 64 --beam-size 512"

uv run python tools/probe_job_queue.py list
uv run python tools/probe_job_queue.py show 1
uv run python tools/probe_job_queue.py tail 1
```

Generic probes get completion reporting when they print one of:

```text
PROGRESS current/total
progress=12.5
12.5%
```

This keeps the platform deliberately small: a persisted job table, detached
subprocesses, logs, runtime, exit status, cancellation, and optional progress
parsing.  Probe-specific checkpointing and CSV writing remain inside each probe.

## Trajectory Structure Classification

The current best factorization of integer trajectory-window supply is:

```text
integer trajectory supply
  = survival to length n
  x row event: odd count u
  x run event: local-minimum count m
  x placement event: AB floor / cascade mass profile
  x endpoint event: near return / closure quality.
```

The overnight `mtail_*` probes indicate that the first large drop is explained
well by the row event alone.  For the near-critical rows studied here,
`u/n \approx 0.63`, and

```text
D(u/n || 1/2) \approx 0.034.
```

The observed supplied-window rate across positive rows fits:

```text
log(match/seed) = 2.999 - 0.03530 n,
half-life about 19.6 rows.
```

This slope is essentially the Bernoulli row large-deviation cost.  Survival
does decline, but much more slowly than exact-row supply.  Conditional on row
supply, the observed local-minimum bands are close to the random fixed-row
cyclic run-count baseline, using

```math
P(M=k \mid n,u)
  = \frac{n}{k}
    \frac{\binom{u-1}{k-1}\binom{n-u-1}{k-1}}{\binom{n}{u}}.
```

Thus the clean current model is:

```text
1. exact near-critical row supply is a parity large-deviation event;
2. supplied m is roughly random-fixed-row typical, not AB-like;
3. AB/high-floor structure requires an additional placement tail;
4. near-return/cycle closure is a further endpoint tail.
```

The reusable classifier is `tools/trajectory_structure_classifier.py`; the
current report is written to
`working_data/trajectory_structure_classification_mtail_current.md`.

## Artifacts

Tools:

- `tools/adversarial_trace_floor.py`
- `tools/run_adversarial_trace_grid.py`
- `tools/backward_tree_row_supply.py`
- `tools/tailored_trace_reverse_probe.py`
- `tools/supply_cross_domain_survey.py`
- `tools/supply_floor_trend.py`
- `tools/beam_mass_supply_search.py`
- `tools/probe_job_queue.py`
- `tools/trajectory_structure_classifier.py`

Notebooks and saved working data:

- `notebooks/nb trees/adversarial_trace_floor_trends.ipynb`
- `working_data/forward_terminals_317_200_120k_seed20270603.csv`
- `working_data/tailored_trace_reverse_317_200_replay_beam32768.csv`
- `working_data/supply_cross_domain_survey_317_200_seed20270603.md`
- `working_data/supply_floor_trend_current.md`

Related notes:

- `docs/research/hercher-local-minimum-affine-program.md`
- `docs/research/rho-dyadic-affine-cascade.md`
- `docs/research/rho-fixed-row-cascade-analysis.md`
