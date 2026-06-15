# Supplied Floor Bound Scenarios

Date: 2026-06-13

Status: first scenario calculation.  This note records what the observed
integer-supplied AB-floor trend would imply for cycle bounds if it could be
promoted to a theorem.

## Setup

The existing finite cycle-length proof uses the AB minimax envelope.  For the
top positive row

```math
u(n)=\left\lfloor \frac{n}{\log_2 3}\right\rfloor,
```

the direct AB envelope is

```math
M_{\text{AB}}(n,u)
\le
\frac{1}{3(2^{n/u-\log_2 3}-1)}.
```

If every positive cycle candidate in row $(n,u)$ had an additional
integer-supplied floor ceiling

```math
F_{\text{sup}}(n)\le f(n),
```

relative to the same-row AB floor, the relevant minimum-coordinate ceiling
would become

```math
M_{\text{sup}}(n,u)
\le
f(n)M_{\text{AB}}(n,u).
```

The current verified range is $2^{71}$.  Thus a supplied-floor theorem would
rule out a row whenever

```math
\log_2 M_{\text{AB}}(n,u)+\log_2 f(n)\le71.
```

The calculations below use the same AB envelope as the finite-length proof and
high-precision arithmetic for the continued-fraction bottleneck rows.

## Current Empirical Fits

The initial fit from `working_data/supply_floor_trend_current.md` was:

```text
all best rows:
  log(top floor) = -0.028 - 0.00725 n
  half-life about 95.6 rows

positive/unknown return rows:
  log(top floor) = -0.214 - 0.00522 n
  half-life about 132.7 rows
```

After the 2026-06-13 row `233`, row `317`, and high-400 scans, the refreshed
trend report `working_data/supply_floor_trend_with_20260613_runs.md` gives:

```text
all best rows:
  log(top floor) = -0.070 - 0.00665 n
  half-life about 104.2 rows

positive/unknown return rows:
  log(top floor) = -0.289 - 0.00380 n
  half-life about 182.4 rows
```

These fits are empirical and heterogeneous.  They are not theorem statements.
They are used here only to estimate what a best-case supplied-floor theorem
would buy.

## Selected Row Calculation

The table below uses the refreshed 2026-06-13 fits.

| row | AB envelope bits | updated all-best adjusted bits | updated positive/unknown adjusted bits | all-best floor | positive/unknown floor |
|---|---:|---:|---:|---:|---:|
| $(65,41)$ | `10.219272` | `9.494678` | `9.445987` | `6.052e-01` | `5.851e-01` |
| $(149,94)$ | `11.706556` | `10.176073` | `10.472763` | `3.462e-01` | `4.252e-01` |
| $(233,147)$ | `12.715205` | `10.378833` | `11.020904` | `1.980e-01` | `3.090e-01` |
| $(317,200)$ | `13.646563` | `10.504301` | `11.491753` | `1.133e-01` | `2.246e-01` |
| $(400,251)$ | `5.790388` | `1.851831` | `3.180553` | `6.522e-02` | `1.638e-01` |
| $(402,253)$ | `6.918352` | `2.960607` | `4.297553` | `6.436e-02` | `1.626e-01` |
| $(485,306)$ | `16.606474` | `11.852434` | `13.530649` | `3.706e-02` | `1.186e-01` |
| $(10{,}439{,}860{,}591,6{,}586{,}818{,}670)$ | `67.555526` | huge negative | huge negative | exponentially tiny | exponentially tiny |

Even the slower positive/unknown fit makes the adjusted ceiling tiny at the
old continued-fraction bottleneck row.  This is not surprising: the AB
envelope can spike at Diophantine near-collisions, but the empirical
supplied-floor fit decays exponentially in $n$.

## Best-Case Reading

If a theorem proved a supplied-floor ceiling of the form

```math
f(n)\le C e^{-cn}
```

with anything close to the observed slopes, then the AB envelope would no
longer be the limiting factor.  Along the upper continued-fraction and
semiconvergent rows checked by the certificate machinery, the maximum adjusted
bit ceiling occurs near row $(485,306)$:

| fit | worst adjusted row | AB bits | predicted floor | adjusted bits |
|---|---|---:|---:|---:|
| all-best | $(485,306)$ | `16.606474` | `3.706e-02` | `11.852434` |
| positive/unknown | $(485,306)$ | `16.606474` | `1.186e-01` | `13.530649` |

Under such a theorem, all larger rows in the checked continued-fraction
frontier are decisively below $2^{71}$.  In practical terms, an exponential
integer-supply floor theorem would be strong enough to eliminate all large
positive cycles after a finite front check, not merely push the existing
finite bound a little higher.

The hard part is proving the supplied-floor ceiling for actual positive
cycle-relevant integer dynamics.

## Constant-Ceiling Sensitivity

A much weaker theorem could say only that every supplied row after some point
has AB-floor ratio at most a constant $f$.  This helps, but it is far less
powerful.

The first upper continued-fraction / semiconvergent bottlenecks after the
current finite bound are:

| row | AB bits | floor needed for adjusted $\le2^{71}$ |
|---|---:|---:|
| $(114{,}208{,}327{,}604,72{,}057{,}431{,}991)$ | `71.884` | `5.417e-01` |
| $(217{,}976{,}794{,}617,137{,}528{,}045{,}312)$ | `75.433` | `4.629e-02` |
| $(1{,}411{,}629{,}234{,}715,890{,}638{,}885{,}193)$ | `78.333` | `6.201e-03` |
| $(2{,}605{,}281{,}674{,}813,1{,}643{,}749{,}725{,}074)$ | `79.456` | `2.847e-03` |
| $(3{,}798{,}934{,}114{,}911,2{,}396{,}860{,}564{,}955)$ | `80.287` | `1.601e-03` |
| $(8{,}573{,}543{,}875{,}303,5{,}409{,}303{,}924{,}479)$ | `84.500` | `8.633e-05` |

Consequences:

- A constant ceiling `f <= 0.5` clears the immediate
  $114{,}208{,}327{,}604$ bottleneck but fails at
  $217{,}976{,}794{,}617$.
- A constant ceiling `f <= 0.05` almost clears the next major bottleneck but is
  not enough; the needed value is about `0.0463`.
- To keep pushing by constant ceilings alone, the required floor ratio rapidly
  falls to `0.0062`, `0.00285`, `0.00160`, and then below `1e-4`.

So the difference between a constant floor theorem and an exponential floor
theorem is decisive.  A constant ceiling can extend the finite bound if it is
very sharp.  An exponential ceiling would plausibly close the large-row regime.

## What Needs To Be Proved

The desired theorem is not a statement about $D\mid\rho$ residue bias.  Recent
modular/CF/equidistribution work shows broad divisibility statistics are
random-looking.

The live theorem would be an integer-supply statement:

```text
positive near-return / cycle-relevant integer dynamics
  -> supplied parity words have AB floor <= C exp(-c n)
```

or at least a sufficiently sharp version on the continued-fraction bottleneck
rows.

A weaker but still useful target is:

```text
for every row after the current finite bound,
supplied AB floor <= required threshold for that row.
```

The required-threshold table above provides the first benchmark values.

## Active Long Runs

Started 2026-06-13:

```bash
uv run python tools/run_adversarial_trace_grid.py \
  --row 233,147 \
  --scan 40:40:12000000 \
  --max-steps 2200 \
  --floor-bits 20 \
  --workers 6 \
  --chunk-size 100000 \
  --seed 2026061301 \
  --csv working_data/adversarial_trace_grid_row233_12m_floor20_seed2026061301.csv \
  --plot working_data/adversarial_trace_grid_row233_12m_floor20_seed2026061301.png

uv run python tools/run_adversarial_trace_grid.py \
  --row 317,200 \
  --scan 40:42:12000000 \
  --max-steps 2600 \
  --floor-bits 24 \
  --workers 6 \
  --chunk-size 100000 \
  --seed 2026061302 \
  --csv working_data/adversarial_trace_grid_row317_12m_floor24_seed2026061302.csv \
  --plot working_data/adversarial_trace_grid_row317_12m_floor24_seed2026061302.png

uv run python tools/run_adversarial_trace_grid.py \
  --row 400,251 \
  --row 402,253 \
  --scan 44:48:15000000 \
  --max-steps 3200 \
  --floor-bits 28 \
  --workers 6 \
  --chunk-size 100000 \
  --seed 2026061303 \
  --csv working_data/adversarial_trace_grid_high400_15m_floor28_seed2026061303.csv \
  --plot working_data/adversarial_trace_grid_high400_15m_floor28_seed2026061303.png
```

These runs write incremental CSVs and can be summarized by:

```bash
uv run python tools/supply_floor_trend.py --data-dir working_data
```

Completed 2026-06-13:

| row | scan | matched | q50 | q90 | top | top $m$ | top $Q$ bits |
|---|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `40:40:12000000` | `15297` | `0.102` | `0.175` | `0.338` | `54` | `7.095` |
| $(317,200)$ | `40:42:12000000` | `440` | `0.073` | `0.101` | `0.216` | `76` | `7.584` |
| $(400,251)$ | `44:48:15000000` | `94` | `0.058` | `0.101` | `0.104` | `92` | `-1.813` |
| $(402,253)$ | `44:48:15000000` | `25` | `0.058` | `0.087` | `0.089` | `91` | `-0.009` |

The completed row `233` and row `317` scans raise the current best floors in
those rows relative to older saved runs.  This relaxes the empirical trend,
especially on the positive/unknown-return subset, and is a useful warning:
the trend should be estimated from concrete replicated row profiles, not from a
single heterogeneous frontier table.
