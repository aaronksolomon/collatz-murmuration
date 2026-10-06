# Step 3 Closure-Cocycle Probe Log

Date: 2026-06-16

Status: append-style working log for closure-cocycle probe results,
hypothesis tests, falsifiers, and sequential findings.

This is the empirical companion to `step3-closure-cocycle-proof-sequence.md`.
Keep theorem statements, cleaned lemma sequences, and current proof targets in
the proof-sequence document.  Use this file for probe runs, failed hypotheses,
parameter choices, result tables, and next falsification gates.

## Working Protocol

Each entry should record:

- the hypothesis being pressured;
- command or tool name;
- row, cap, source class, sample size, and seed;
- output paths under `working_data/`;
- compact result table;
- interpretation and next gate.

Prefer targeted probes over broad observable scans.  The current target is the
entry-barrier formulation:

```text
AB-like high-floor / low-Green structure appears to force row-scale
parity-cylinder entry.
```

In rooted coordinates, write

```math
e_j=\log_2 R_j,\qquad c_j=-\log_2|K_j|.
```

The low-entry near-return region is

```text
e_j < B,  c_j > n - 1 - B + Q.
```

The first falsifier is therefore not tiny $K_j$ at any root.  It is a
high-floor, low-Green, AB-like word with some positive root satisfying
$R_j<2^B$.

## Current Hypotheses

### H1: Bounded AB Perturbations Have Row-Scale Entry

For AB plus bounded local perturbations, the minimum positive cylinder residue
stays near row scale:

```math
\min_{j:R_j>0}\log_2 R_j \ge n-C(d),
```

where $d$ is the perturbation depth or a comparable AB-local complexity
parameter.

Expected failure mode: at higher depth, a word enters the low section, but its
AB floor and Green profile have already degraded enough that it no longer
belongs to the dangerous class.

### H2: Low-Entry Exact Supply Has High Closure Precision But Low Floor

Exact low-entry supplied words should satisfy high $c_j$ by construction, but
their AB-normalized lower-envelope floor should remain well below the AB-local
danger frontier.

Expected failure mode: a low-entry supplied word retains high floor and low
Green displacement at large row.

### H3: $K_j$ Cancellation Is Secondary Until Entry Occurs

All-root $K_j$ precision can be large for AB-local and random controls, but
those roots are not low-entry roots.  The $K_j$ cancellation problem becomes
primary only after a dangerous class reaches $R_j<2^B$.

Expected failure mode: a dangerous AB-like word reaches low entry, and then
the only remaining obstruction is whether $K_j$ precision passes the return
threshold.

## 2026-06-16: Checkpoint Read Before Entry-Barrier Refactor

Source:

- `step3-closure-cocycle-proof-sequence.md`
- `tools/probe_closure_cocycle_local_response.py`
- existing `working_data/closure_cocycle_*_summary.csv`

Findings:

| row | cap | class | count | floor top | Green q50/q90/top | min entry bits | low-entry records |
|---:|---:|---|---:|---:|---:|---:|---:|
| $(89,56)$ | `22` | AB | `1` | `1.000` | `0.000/0.000/0.000` | `84.173/84.173/84.173` | `0` |
| $(89,56)$ | `22` | H2 | `1848` | `1.000` | `0.564/1.138/1.466` | `73.105/80.100/82.776` | `0` |
| $(89,56)$ | `22` | swap-4 | `1000` | `0.949` | `1.280/1.905/2.657` | `74.252/80.216/82.814` | `0` |
| $(233,147)$ | `24` | AB | `1` | `1.000` | `0.000/0.000/0.000` | `227.072/227.072/227.072` | `0` |
| $(233,147)$ | `24` | H2 sample | `4000` | `1.000` | `0.571/1.243/1.520` | `214.181/222.712/225.351` | `0` |
| $(233,147)$ | `24` | swap-8 | `1500` | `0.763` | `1.941/2.725/4.229` | `215.112/222.719/225.441` | `0` |

Exact low-entry contrast:

| row | cap | count | floor q50/q90/top | Green q50/q90/top | $K$ bits q50/q90/top | min entry bits min/q10/q50 |
|---:|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | `22` | `14895` | `0.219/0.354/0.563` | `2.194/2.835/3.701` | `70.014/72.260/81.232` | `10.303/18.435/20.681` |
| $(233,147)$ | `24` | `62` | `0.088/0.175/0.186` | `3.505/3.924/3.987` | `216.031/216.667/218.696` | `20.411/22.442/23.077` |

Interpretation:

```text
AB-local high-floor samples retain high floor but remain at row-scale entry.
Exact low-entry supply has huge closure precision but has already paid large
floor/Green cost.
```

Next probe target:

```text
Make entry, not K precision, the primary Gate 1 observable.  Track
min_entry_bits, row-scale deficit n - min_entry_bits, cap margin
min_entry_bits - B, and the top floor retained near each entry band.
```

## 2026-06-16: Entry-Barrier Probe Surface

Tool:

- `tools/probe_closure_entry_barrier.py`

Purpose:

```text
Score the same exact closure roots as the local-response probe, but make
minimum positive cylinder entry the primary observable.
```

New primary columns:

- `min_entry_bits`: $\min_{j:R_j>0}\log_2 R_j$;
- `entry_deficit_bits`: $n-\min_j\log_2 R_j$;
- `cap_margin_bits`: $\min_j\log_2 R_j-B$;
- `low_entry_root_count`: roots with $0<R_j<2^B$.

Smoke command:

```bash
uv run python tools/probe_closure_entry_barrier.py \
  --row 34,21 \
  --cap-bits 16 \
  --max-h2 20 \
  --swap-depth 2 \
  --samples-per-depth 10 \
  --random-samples 5 \
  --seed 2026061605 \
  --record-csv working_data/closure_entry_barrier_smoke_row34_21_B16_records.csv \
  --summary-csv working_data/closure_entry_barrier_smoke_row34_21_B16_summary.csv
```

Smoke result:

| row | cap | group | count | floor top/q90 | entry bits min/q10/q50 | deficit q50/top | cap margin min | low-entry records |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| $(34,21)$ | `16` | AB | `1` | `1.000/1.000` | `28.378/28.378/28.378` | `5.622/5.622` | `12.378` | `0` |
| $(34,21)$ | `16` | H2 sample | `20` | `0.979/0.870` | `25.920/26.663/29.836` | `4.164/8.080` | `9.920` | `0` |
| $(34,21)$ | `16` | swap-2 | `10` | `0.838/0.815` | `26.538/26.728/29.297` | `4.703/7.462` | `10.538` | `0` |

Interpretation: CLI and exact scorer work.  Even in this small smoke, the
entry barrier is visible at a cap margin of roughly `10` bits or more.

## 2026-06-16: Modest Row/Depth Entry Scaling Pass

Command:

```bash
uv run python tools/probe_closure_entry_barrier.py \
  --row 89,56 \
  --row 145,91 \
  --row 233,147 \
  --cap-bits 24 \
  --max-h2 300 \
  --swap-depth 2 \
  --swap-depth 4 \
  --swap-depth 8 \
  --samples-per-depth 80 \
  --random-samples 30 \
  --progress-every 200 \
  --seed 2026061606 \
  --record-csv working_data/closure_entry_barrier_rows89_145_233_B24_seed2026061606_records.csv \
  --summary-csv working_data/closure_entry_barrier_rows89_145_233_B24_seed2026061606_summary.csv
```

Outputs:

- `working_data/closure_entry_barrier_rows89_145_233_B24_seed2026061606_records.csv`
- `working_data/closure_entry_barrier_rows89_145_233_B24_seed2026061606_summary.csv`

Compact result:

| row | cap | group | count | floor top/q90 | entry bits min/q10/q50 | deficit q50/top | cap margin min | low-entry records |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | `24` | AB | `1` | `1.000/1.000` | `84.173/84.173/84.173` | `4.827/4.827` | `60.173` | `0` |
| $(89,56)$ | `24` | H2 sample | `300` | `0.991/0.948` | `76.689/79.913/82.753` | `6.247/12.311` | `52.689` | `0` |
| $(89,56)$ | `24` | swap-8 | `80` | `0.594/0.462` | `78.333/80.212/83.122` | `5.878/10.667` | `54.333` | `0` |
| $(145,91)$ | `24` | AB | `1` | `1.000/1.000` | `136.126/136.126/136.126` | `8.874/8.874` | `112.126` | `0` |
| $(145,91)$ | `24` | H2 sample | `300` | `0.992/0.932` | `128.551/135.170/137.958` | `7.042/16.449` | `104.551` | `0` |
| $(145,91)$ | `24` | swap-8 | `80` | `0.687/0.472` | `126.177/135.624/138.335` | `6.665/18.823` | `102.177` | `0` |
| $(233,147)$ | `24` | AB | `1` | `1.000/1.000` | `227.072/227.072/227.072` | `5.928/5.928` | `203.072` | `0` |
| $(233,147)$ | `24` | H2 sample | `300` | `0.993/0.923` | `214.181/222.913/225.569` | `7.431/18.819` | `190.181` | `0` |
| $(233,147)$ | `24` | swap-8 | `80` | `0.663/0.447` | `216.134/222.754/225.945` | `7.055/16.866` | `192.134` | `0` |

Interpretation:

```text
The entry barrier remains the active obstruction.  The lowest sampled
AB-local roots are still far above the low-entry cap: roughly 53 bits above
cap for row 89, 102 bits above cap for row 145, and 190 bits above cap for
row 233.
```

The row-scale deficit $n-\min e_j$ is small in the median and remains bounded
in these samples.  The largest sampled deficits, about `12`, `19`, and `19`
bits respectively, are still nowhere near enough to approach $B=24$ at larger
rows.

Next gates:

1. Increase depth and sample count only for the entry observable, because no
   low-entry AB-like contact has appeared.
2. Add imported exact low-entry words to this entry-focused surface as a
   contrast group.
3. If a high-floor / low-Green word reaches low entry, switch the primary
   observable back to low-entry $K$ precision and pressure the carry
   cancellation barrier.

## 2026-06-16: Imported Frontier Overlay Caution

Tool update:

- `tools/probe_closure_entry_barrier.py` now accepts `--word-csv` and
  `--word-group`, using the same imported word reader as the older
  local-response probe.

Command:

```bash
uv run python tools/probe_closure_entry_barrier.py \
  --row 233,147 \
  --cap-bits 24 \
  --skip-h2 \
  --word-csv working_data/low_entry_floor_frontier_row233_1m_seed2026061539.csv \
  --word-group low-entry \
  --seed 2026061607 \
  --record-csv working_data/closure_entry_barrier_row233_low_entry_overlay_seed2026061607_records.csv \
  --summary-csv working_data/closure_entry_barrier_row233_low_entry_overlay_seed2026061607_summary.csv
```

Output:

- `working_data/closure_entry_barrier_row233_low_entry_overlay_seed2026061607_records.csv`
- `working_data/closure_entry_barrier_row233_low_entry_overlay_seed2026061607_summary.csv`

Result:

| row | cap | group | count | floor top/q90 | Green q50/q90 | entry bits min/q10/q50 | cap margin min | low-entry records |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `24` | AB | `1` | `1.000/1.000` | `0.000/0.000` | `227.072/227.072/227.072` | `203.072` | `0` |
| $(233,147)$ | `24` | imported low-entry frontier | `17` | `0.192/0.165` | `3.158/3.904` | `41.012/44.765/46.240` | `17.012` | `0` |

Interpretation:

```text
Do not conflate every previous "low-entry frontier" CSV with exact
base-residue low-entry under the closure-cocycle cap.
```

These imported frontier words have relatively low entry compared with AB, but
not roots below $B=24$ in the exact closure scorer.  The clean exact
base-residue contrast remains the earlier
`closure_cocycle_exact_low_entry_*` overlay.  Future imported overlays should
prefer source CSVs that preserve the exact base-residue low-entry words, or
the entry probe should be run directly from the low-entry language generator.

Current conclusion unchanged: no AB-like high-floor / low-Green contact with
the low-entry base section has appeared, so the $K_j$ carry-cancellation
barrier remains deferred.

## 2026-06-16: Conditional Entry Frontier Summary

Tool:

- `tools/summarize_closure_entry_frontier.py`

Purpose:

```text
Convert entry-barrier records into candidate theorem constants:
high floor and low Green loss => bounded row-scale entry deficit.
```

Command:

```bash
uv run python tools/summarize_closure_entry_frontier.py \
  --record-csv working_data/closure_entry_barrier_rows89_145_233_B24_seed2026061606_records.csv \
  --floor-min 0.5 \
  --floor-min 0.7 \
  --floor-min 0.9 \
  --green-max 1.0 \
  --green-max 1.5 \
  --green-max 2.0 \
  --summary-csv working_data/closure_entry_frontier_rows89_145_233_B24_seed2026061606_summary.csv
```

Output:

- `working_data/closure_entry_frontier_rows89_145_233_B24_seed2026061606_summary.csv`

Most useful cells:

| row | group | floor min | Green max | pass/total | deficit q50/q90/top | cap margin min |
|---:|---|---:|---:|---:|---:|---:|
| $(89,56)$ | H2 | `0.9` | `1.0` | `51/300` | `6.330/10.238/12.183` | `52.817` |
| $(89,56)$ | swap-2 | `0.9` | `1.0` | `1/80` | `5.693/5.693/5.693` | `59.307` |
| $(145,91)$ | H2 | `0.9` | `1.0` | `42/300` | `7.052/8.662/11.390` | `109.610` |
| $(145,91)$ | swap-2 | `0.9` | `1.0` | `1/80` | `7.648/7.648/7.648` | `113.352` |
| $(145,91)$ | swap-4 | `0.9` | `1.0` | `1/80` | `5.853/5.853/5.853` | `115.147` |
| $(233,147)$ | H2 | `0.9` | `1.0` | `40/300` | `7.302/10.089/13.276` | `195.724` |
| $(233,147)$ | swap-2 | `0.9` | `1.0` | `3/80` | `7.404/7.682/7.682` | `201.318` |

Read:

```text
Conditioning on high floor does not move the AB-like samples toward low
entry.  It usually tightens the observed entry deficit.
```

At the current sample scale, a conservative restricted-theorem shape is:

```math
F_A(w)\ge 0.9,\quad G_A(w)\le 1.0,\quad
w\in\text{bounded AB-neighborhood}
\quad\Longrightarrow\quad
n-\min_{j:R_j>0}\log_2 R_j \lesssim 14.
```

This is not a theorem and not yet a robust constant.  It is the right next
falsification target: try to break a row-independent deficit bound around
`14--20` bits for high-floor / low-Green AB-local words.  If the bound
survives at larger depth and rows, it becomes the first concrete entry-barrier
lemma candidate.

## 2026-06-16: Deeper Entry-Deficit Pressure, Rows 233 And 377

First attempted row pair:

```text
(233,147), (377,238)
```

The run aborted after row 233 because $(377,238)$ has negative denominator.
The corrected positive-denominator row was $(377,237)$.

Command:

```bash
uv run python tools/probe_closure_entry_barrier.py \
  --row 233,147 \
  --row 377,237 \
  --cap-bits 24 \
  --max-h2 1500 \
  --swap-depth 2 \
  --swap-depth 4 \
  --swap-depth 8 \
  --swap-depth 16 \
  --swap-depth 32 \
  --samples-per-depth 300 \
  --random-samples 100 \
  --progress-every 500 \
  --seed 2026061609 \
  --record-csv working_data/closure_entry_barrier_rows233_377_B24_deep_seed2026061609_records.csv \
  --summary-csv working_data/closure_entry_barrier_rows233_377_B24_deep_seed2026061609_summary.csv
```

Outputs:

- `working_data/closure_entry_barrier_rows233_377_B24_deep_seed2026061609.log`
- `working_data/closure_entry_barrier_rows233_377_B24_deep_seed2026061609_records.csv`
- `working_data/closure_entry_barrier_rows233_377_B24_deep_seed2026061609_summary.csv`

Entry-barrier summary:

| row | cap | group | count | floor top/q90 | entry bits min/q10/q50 | deficit q50/top | cap margin min | low-entry records |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `24` | H2 | `1500` | `0.997/0.939` | `212.924/222.852/225.390` | `7.610/20.076` | `188.924` | `0` |
| $(233,147)$ | `24` | swap-2 | `300` | `0.960/0.791` | `217.410/222.815/225.310` | `7.690/15.590` | `193.410` | `0` |
| $(233,147)$ | `24` | swap-8 | `300` | `0.735/0.422` | `218.381/223.036/225.457` | `7.543/14.619` | `194.381` | `0` |
| $(233,147)$ | `24` | swap-16 | `300` | `0.446/0.283` | `217.635/222.868/225.526` | `7.474/15.365` | `193.635` | `0` |
| $(233,147)$ | `24` | swap-32 | `300` | `0.373/0.239` | `214.433/222.004/225.447` | `7.553/18.567` | `190.433` | `0` |
| $(377,237)$ | `24` | H2 | `1500` | `0.998/0.923` | `356.704/365.836/368.694` | `8.306/20.296` | `332.704` | `0` |
| $(377,237)$ | `24` | swap-2 | `300` | `0.957/0.734` | `358.588/366.051/368.732` | `8.268/18.412` | `334.588` | `0` |
| $(377,237)$ | `24` | swap-8 | `300` | `0.595/0.396` | `359.720/365.876/368.661` | `8.339/17.280` | `335.720` | `0` |
| $(377,237)$ | `24` | swap-16 | `300` | `0.522/0.252` | `360.454/365.816/368.582` | `8.418/16.546` | `336.454` | `0` |
| $(377,237)$ | `24` | swap-32 | `300` | `0.395/0.175` | `359.942/365.837/368.716` | `8.284/17.058` | `335.942` | `0` |

Frontier summarizer command:

```bash
uv run python tools/summarize_closure_entry_frontier.py \
  --record-csv working_data/closure_entry_barrier_rows233_377_B24_deep_seed2026061609_records.csv \
  --floor-min 0.5 \
  --floor-min 0.7 \
  --floor-min 0.9 \
  --green-max 1.0 \
  --green-max 1.5 \
  --green-max 2.0 \
  --summary-csv working_data/closure_entry_frontier_rows233_377_B24_deep_seed2026061609_summary.csv
```

Output:

- `working_data/closure_entry_frontier_rows233_377_B24_deep_seed2026061609_summary.csv`

High-floor / low-Green frontier cells:

| row | group | floor min | Green max | pass/total | deficit q50/q90/top | cap margin min |
|---:|---|---:|---:|---:|---:|---:|
| $(233,147)$ | H2 | `0.9` | `1.0` | `256/1500` | `7.644/10.292/16.455` | `192.545` |
| $(233,147)$ | swap-2 | `0.9` | `1.0` | `5/300` | `7.657/10.478/10.478` | `198.522` |
| $(377,237)$ | H2 | `0.9` | `1.0` | `195/1500` | `8.393/11.697/18.098` | `334.902` |
| $(377,237)$ | swap-2 | `0.9` | `1.0` | `4/300` | `8.579/9.118/9.118` | `343.882` |

Read:

```text
No sampled AB-local class reached the low-entry base section.  The deeper run
does pressure the provisional deficit constant: H2 produced top deficits near
20 overall, and high-floor/low-Green H2 reached 18.098 at row 377.  But the
low-entry cap margin remains enormous, and high-floor swap-depth survivors are
tighter than H2 rather than looser.
```

Updated falsifiable target:

```math
F_A(w)\ge 0.9,\quad G_A(w)\le 1.0,\quad
w\in\text{bounded AB-neighborhood}
\quad\Longrightarrow\quad
n-\min_{j:R_j>0}\log_2 R_j \le 24
```

for the currently sampled rows/depths.  The constant `14--20` was too tight
as a universal exploratory cap once H2 was sampled more deeply; `24` is a
better next falsification line.  This is still far stronger than needed for
fixed low caps such as $B=24$ at large row.

Next pressure:

1. Exhaust H2 for row $(233,147)$ or a nearby larger row if feasible; H2 is
   currently the worst high-floor entry-deficit source.
2. Add a targeted "lowest entry under floor/Green thresholds" optimizer rather
   than uniform random swaps, because uniform high-depth samples mostly lose
   floor before stressing the entry bound.
3. Keep $K_j$ deferred until some high-floor / low-Green sample has
   `low_entry_root_count > 0`.

## 2026-06-16: Coordinate Correction, H2 Is Only A Generator

Concern:

```text
H2/H4 metrics are a carryover from the AB local-response work.  They are useful
for generating pressure examples, but they are not the theorem coordinate.
```

Cleaner coordinate:

For a rooted word, compute the triangular parity-cylinder address bits

```math
R=\sum_{t=0}^{n-1}\ell_t2^t.
```

Low entry $R<2^B$ means all high address bits vanish:

```math
\ell_t=0\quad(t\ge B).
```

The certificate for the entry barrier is therefore a set bit $\ell_h=1$ in the
high tail.  A row-scale certificate with constant $C$ is a set bit with
$h\ge n-C$.

New tool:

- `tools/probe_closure_entry_certificate.py`

This records, at the minimum-entry root:

- highest set triangular-address bit;
- integer entry deficit $n-h$;
- high-tail obstruction bit above the cap;
- whether $h\ge n-C$;
- high-tail set-bit weight.

Smoke command:

```bash
uv run python tools/probe_closure_entry_certificate.py \
  --row 89,56 \
  --cap-bits 24 \
  --deficit-cap 24 \
  --max-h2 80 \
  --swap-depth 2 \
  --samples-per-depth 20 \
  --random-samples 10 \
  --floor-min 0.9 \
  --green-max 1.0 \
  --seed 2026061610 \
  --record-csv working_data/closure_entry_certificate_smoke_row89_B24_seed2026061610.csv
```

Smoke read:

| row | group | pass/total | certified | deficit top | tail weight q50/top |
|---:|---|---:|---:|---:|---:|
| $(89,56)$ | AB | `1/1` | `1/1` | `5` | `22/22` |
| $(89,56)$ | H2 | `15/80` | `15/15` | `11` | `29/38` |

Follow-up command:

```bash
uv run python tools/probe_closure_entry_certificate.py \
  --row 233,147 \
  --row 377,237 \
  --cap-bits 24 \
  --deficit-cap 24 \
  --max-h2 300 \
  --swap-depth 2 \
  --swap-depth 4 \
  --swap-depth 8 \
  --samples-per-depth 80 \
  --random-samples 20 \
  --floor-min 0.9 \
  --green-max 1.0 \
  --progress-every 250 \
  --seed 2026061611 \
  --record-csv working_data/closure_entry_certificate_rows233_377_B24_C24_seed2026061611.csv
```

Result:

| row | group | pass/total | certified with $C=24$ | deficit top | tail weight q50/top |
|---:|---|---:|---:|---:|---:|
| $(233,147)$ | AB | `1/1` | `1/1` | `6` | `89/89` |
| $(233,147)$ | H2 | `48/300` | `48/48` | `13` | `99/117` |
| $(233,147)$ | swap-2 | `3/80` | `3/3` | `11` | `98/100` |
| $(377,237)$ | AB | `1/1` | `1/1` | `8` | `165/165` |
| $(377,237)$ | H2 | `29/300` | `29/29` | `11` | `173/189` |

Interpretation:

```text
The cleaner triangular-address coordinate sharpens the read.  In the
high-floor / low-Green slice, every sampled record has a row-scale address-bit
certificate with C=24.  The theorem candidate should be "AB-like structure
forces a high triangular address bit," not "H2 has large entry."
```

This also suggests a better next probe: search directly over triangular
address certificates under floor/Green constraints, rather than sampling
Hamming shells.

## 2026-06-16: Algebraic Recurrence Statement For The Address Certificate

The triangular address gives a cleaner recurrence than the Hamming-shell
language.

For a rooted word, write the accelerated prefix state as

```math
x_j=\frac{3^{s_j}x+A_j}{2^j},\qquad s_j=\sum_{i<j}w_i.
```

Build the residue bits

```math
R^{<j}=\sum_{i<j}\ell_i2^i
```

and define

```math
q_j=\frac{3^{s_j}R^{<j}+A_j}{2^j}.
```

Then $q_j$ is an integer, and the next address bit is

```math
\ell_j\equiv w_j-q_j\pmod 2.
```

The quotient update is

```math
q_{j+1}
=
\frac{(1+2w_j)q_j+(1+2w_j)3^{s_j}\ell_j+w_j}{2}.
```

Crucial simplification:

```text
If R < 2^B, then ell_j=0 for every j>=B, so for j>=B:
q_{j+1}=C_{w_j}(q_j).
```

Thus low-entry means the high suffix of the rooted word is an actual integer
parity itinerary for the derived quotient $q_B$.  A high address bit is not
just a numerical obstruction; it is a parity-itinerary mismatch:

```math
\ell_h=1
\quad\Longleftrightarrow\quad
q_h\not\equiv w_h\pmod 2.
```

This gives the proof target in quotient language:

```math
F_A(w)\ge f,\quad G_A(w)\le g
\quad\Longrightarrow\quad
\exists h\ge n-C:\ q_h\not\equiv w_h\pmod 2.
```

Interpretation:

```text
AB-like high-floor structure should be incompatible with the high suffix being
an integer itinerary of its triangular quotient.
```

This is now the cleanest algebraic formulation of the entry barrier.  H2/H4
should remain only finite audit families for this quotient/address statement.

## 2026-06-16: Two-Sided Bridge Probe, Forced Suffix Versus AB-Like Certificate

This entry tests both sides of the bridge:

1. **Forced-zero suffix side.**  Exact low-entry language means
   $\ell_j=0$ for all $j\ge B$, equivalently the high suffix is an integer
   itinerary for $q_B$.
2. **AB-like certificate side.**  High-floor / low-Green AB-like words should
   force high triangular address bits, certifying that the high suffix is not
   such an itinerary.

### Forced-Zero Suffix Side

Command:

```bash
uv run python tools/probe_low_entry_language_certificate.py \
  --row 145,91 \
  --cap-bits 20 \
  --return-threshold 0 \
  --return-threshold 4 \
  --return-threshold 7 \
  --progress-every 200000 \
  --output-prefix working_data/low_entry_language_row145_91_B20_seed2026061612
```

Outputs:

- `working_data/low_entry_language_row145_91_B20_seed2026061612.log`
- `working_data/low_entry_language_row145_91_B20_seed2026061612_summary.csv`
- `working_data/low_entry_language_row145_91_B20_seed2026061612_records.csv`

Result:

| row | B | starts | matched | Q gate | count | floor q50/q90/q99/top | Green q50/q90/q99/top | top floor/Q |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $(145,91)$ | `20` | `1048575` | `191` | `0` | `191` | `0.203/0.237/0.289/0.312` | `2.303/3.302/4.347/4.512` | `0.312/0.508` |
| $(145,91)$ | `20` | `1048575` | `191` | `4` | `0` | `-/-/-/-` | `-/-/-/-` | `-` |
| $(145,91)$ | `20` | `1048575` | `191` | `7` | `0` | `-/-/-/-` | `-/-/-/-` | `-` |

Read:

```text
Forcing the high suffix to be an integer itinerary is extremely damaging in
this row/cap: very few words match the row, the best floor is only 0.312, and
none have meaningful near-return quality above Q=4.
```

### AB-Like Certificate Side

Command:

```bash
uv run python tools/probe_closure_entry_certificate.py \
  --row 145,91 \
  --cap-bits 20 \
  --deficit-cap 24 \
  --max-h2 500 \
  --swap-depth 2 \
  --swap-depth 4 \
  --swap-depth 8 \
  --samples-per-depth 100 \
  --random-samples 20 \
  --floor-min 0.9 \
  --green-max 1.0 \
  --progress-every 300 \
  --seed 2026061613 \
  --record-csv working_data/closure_entry_certificate_row145_B20_C24_seed2026061613.csv
```

Result:

| row | group | pass/total | certified with $C=24$ | deficit top | tail weight q50/top |
|---:|---|---:|---:|---:|---:|
| $(145,91)$ | AB | `1/1` | `1/1` | `9` | `44/44` |
| $(145,91)$ | H2 | `70/500` | `70/70` | `12` | `59/73` |
| $(145,91)$ | swap-2 | `4/100` | `4/4` | `9` | `62/64` |

Read:

```text
The two directions match.  Forced integer-itinerary suffixes have low floor;
high-floor / low-Green AB-like words have thick high address tails and
row-scale mismatch certificates.
```

Bridge status:

```text
The data now supports a genuine contrapositive lemma:

long high suffix integer itinerary
  => lower-envelope / Green damage.
```

The proof path should try to show that the ordinary integer branch recurrence
on the high suffix imposes enough prefix-mass displacement to lower the
AB-normalized floor.

## 2026-06-16: Integer-Itinerary Damage Diagnostics

Purpose: after the triangular equivalence, test which deterministic mechanism
is visible inside the exact forced low-entry / integer-itinerary language.
The new probe is `tools/probe_integer_itinerary_diagnostics.py`.  It reuses the
exact low-entry scorer and adds:

- medium-arc suffix odd-count discrepancy;
- suffix-prefix excess;
- quotient-scale spread along the forced integer itinerary;
- existing AB floor, Green loss, and prefix-mass displacement scores.

### Row $(145,91)$, $B=20$, $C=24$

Command:

```bash
uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 145,91 \
  --cap-bits 20 \
  --suffix-stop-deficit 24 \
  --min-arc-length 16 \
  --output working_data/integer_itinerary_diagnostics_row145_91_B20_C24_minarc16.csv
```

Output:

- `working_data/integer_itinerary_diagnostics_row145_91_B20_C24_minarc16.csv`

Result:

| diagnostic | q50/q90/q99/top |
|---|---:|
| floor | `0.203/0.237/0.289/0.312` |
| return bits | `0.508/0.509/0.511/0.519` |
| Green loss bits | `2.303/3.302/4.347/4.512` |
| mass delay | `0.367/0.408/0.425/0.426` |
| max arc density error | `0.261/0.315/0.315/0.378` |
| max arc sigma error | `1.189/1.339/1.429/1.510` |
| quotient spread bits | `11.451/12.716/14.961/14.961` |

Selected records:

| selected record | start | floor | Q | Green | delay | arc sigma | q spread |
|---|---:|---:|---:|---:|---:|---:|---:|
| top floor | `655871` | `0.312` | `0.508` | `1.681` | `0.259` | `1.109` | `9.131` |
| top Q | `212639` | `0.099` | `0.519` | `3.343` | `0.408` | `1.510` | `13.129` |
| top danger | `979065` | `0.289` | `0.508` | `1.792` | `0.310` | `1.013` | `7.549` |

### Row $(89,56)$, $B=20$, $C=16$

Command:

```bash
uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 89,56 \
  --cap-bits 20 \
  --suffix-stop-deficit 16 \
  --min-arc-length 12 \
  --output working_data/integer_itinerary_diagnostics_row89_56_B20_C16_minarc12.csv
```

Output:

- `working_data/integer_itinerary_diagnostics_row89_56_B20_C16_minarc12.csv`

Result:

| diagnostic | q50/q90/q99/top |
|---|---:|
| floor | `0.220/0.358/0.469/0.505` |
| return bits | `2.453/2.470/2.911/3.404` |
| Green loss bits | `2.183/2.820/3.399/3.571` |
| mass delay | `0.369/0.409/0.429/0.433` |
| max arc density error | `0.287/0.371/0.415/0.552` |
| max arc sigma error | `1.025/1.337/1.629/2.017` |
| quotient spread bits | `6.905/9.395/12.226/15.055` |

Selected records:

| selected record | start | floor | Q | Green | delay | arc sigma | q spread |
|---|---:|---:|---:|---:|---:|---:|---:|
| top floor | `247387` | `0.505` | `2.453` | `0.986` | `0.261` | `0.661` | `4.869` |
| top Q | `1263` | `0.174` | `3.404` | `2.524` | `0.386` | `1.146` | `9.124` |
| top danger | `1042287` | `0.470` | `2.452` | `1.088` | `0.266` | `0.605` | `3.961` |

Read:

```text
The parity-fluctuation signal exists but is not a clean standalone separator.
The durable damage package is: lower floor, positive Green loss, delayed
reciprocal-prefix mass, and large quotient-scale variation along the forced
integer itinerary.
```

Proof implication:

```text
Lemma 2 should probably be attacked as a mixed prefix-mass / quotient-scale
inequality.  Parity fluctuation remains useful as a local diagnostic, but H2
and raw arc discrepancy are not theorem coordinates.
```

### Pressure-Gate Reruns

The diagnostic probe was extended with configurable pressure gates.  The goal
is to search directly for records that keep high floor while simultaneously
keeping Green loss, mass delay, and quotient spread small.

Commands:

```bash
uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 89,56 \
  --cap-bits 20 \
  --suffix-stop-deficit 16 \
  --min-arc-length 12 \
  --floor-gate 0.5 \
  --green-gate 1.0 \
  --mass-delay-gate 0.27 \
  --quotient-spread-gate 5.0 \
  --output working_data/integer_itinerary_pressure_row89_56_B20_C16.csv

uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 89,56 \
  --cap-bits 20 \
  --suffix-stop-deficit 16 \
  --min-arc-length 12 \
  --floor-gate 0.55 \
  --green-gate 1.0 \
  --mass-delay-gate 0.27 \
  --quotient-spread-gate 5.0 \
  --output working_data/integer_itinerary_pressure_row89_56_B20_C16_floor055.csv

uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 145,91 \
  --cap-bits 20 \
  --suffix-stop-deficit 24 \
  --min-arc-length 16 \
  --floor-gate 0.3 \
  --green-gate 1.0 \
  --mass-delay-gate 0.27 \
  --quotient-spread-gate 5.0 \
  --output working_data/integer_itinerary_pressure_row145_91_B20_C24.csv
```

Additional calibration outputs:

- `working_data/integer_itinerary_pressure_row89_56_B18_C16.csv`
- `working_data/integer_itinerary_pressure_row145_91_B18_C24.csv`

Result:

| row | cap | floor gate | Green gate | mass-delay gate | quotient-spread gate | all-gate survivors | best all-gate record |
|---:|---:|---:|---:|---:|---:|---:|---|
| $(89,56)$ | `20` | `0.50` | `1.0` | `0.27` | `5.0` | `1` | floor `0.505`, Green `0.986`, delay `0.261`, spread `4.869` |
| $(89,56)$ | `20` | `0.55` | `1.0` | `0.27` | `5.0` | `0` | - |
| $(89,56)$ | `18` | `0.50` | `1.0` | `0.27` | `5.0` | `1` | same top-floor edge |
| $(145,91)$ | `20` | `0.30` | `1.0` | `0.27` | `5.0` | `0` | - |
| $(145,91)$ | `18` | `0.30` | `1.0` | `0.27` | `5.0` | `0` | - |

Read:

```text
There is one small-row edge survivor at (89,56), but it is just barely above
floor 0.50 and disappears at floor 0.55.  In the longer row (145,91), even the
much weaker floor gate 0.30 has no all-gate survivors.
```

Proof implication:

```text
The bridge should be formulated with row-dependent or finite-front constants.
The likely large-row theorem is not "every forced suffix has huge parity
fluctuation"; it is "forced suffixes cannot stay in the joint high-floor,
low-Green, low-mass-delay, low-quotient-spread cell."
```

### Decomposition Analyzer

`tools/analyze_integer_itinerary_decomposition.py` was added to test proposed
two-stage implications over saved diagnostic CSVs without rerunning exact
enumeration.

Candidate decomposition:

```text
low quotient spread -> mass delay -> floor/Green damage.
```

Runs:

```bash
uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_diagnostics_row89_56_B20_C16_minarc12.csv \
  --quotient-spread-gate 5.0 \
  --mass-delay-gate 0.27 \
  --floor-gate 0.5 \
  --green-gate 1.0

uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_diagnostics_row89_56_B20_C16_minarc12.csv \
  --quotient-spread-gate 5.0 \
  --mass-delay-gate 0.27 \
  --floor-gate 0.55 \
  --green-gate 1.0

uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_diagnostics_row145_91_B20_C24_minarc16.csv \
  --quotient-spread-gate 5.0 \
  --mass-delay-gate 0.27 \
  --floor-gate 0.3 \
  --green-gate 1.0
```

Results:

| dataset | implication | antecedent | counterexamples | best counterexample |
|---|---|---:|---:|---|
| $(89,56)$, floor gate `0.50` | low quotient spread $\Rightarrow$ high mass delay | `301` | `44` | floor `0.505`, Green `0.986`, delay `0.261`, spread `4.869` |
| $(89,56)$, floor gate `0.50` | low mass delay $\Rightarrow$ floor/Green damage | `106` | `1` | same edge survivor |
| $(89,56)$, floor gate `0.55` | low mass delay $\Rightarrow$ floor/Green damage | `106` | `0` | - |
| $(145,91)$, floor gate `0.30` | low quotient spread $\Rightarrow$ high mass delay | `0` | `0` | - |
| $(145,91)$, floor gate `0.30` | low mass delay $\Rightarrow$ floor/Green damage | `2` | `0` | - |

Additional quotient-spread sweep:

| dataset | quotient spread gate | low-spread antecedent | low-delay counterexamples |
|---|---:|---:|---:|
| $(89,56)$ | `4.0` | `35` | `1` |
| $(145,91)$ | `8.0` | `23` | `0` |
| $(145,91)$ | `10.0` | `85` | `2` |

Read:

```text
The naive first sublemma is too strong in small rows: low quotient spread does
not by itself force mass delay at (89,56).  The second sublemma is more stable:
low mass delay forces floor/Green damage once the floor gate is above the
small-row edge, and it already holds in the longer row under a much weaker
floor gate.
```

Working theorem shape:

```text
For large rows, prove the joint implication:

forced integer-itinerary suffix
  + low quotient spread
  + low mass delay
  -> floor/Green damage.

Then separately test whether "low quotient spread -> mass delay" emerges as a
large-row simplification rather than a universal finite-row fact.
```

### Higher-Row And Parity-Gate Check

The next pressure run tested whether small-row complexity disappears at a
larger row and whether parity fluctuation might become a usable simplification.

Commands:

```bash
uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 233,147 \
  --cap-bits 20 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --floor-gate 0.2 \
  --green-gate 1.0 \
  --mass-delay-gate 0.27 \
  --quotient-spread-gate 8.0 \
  --output working_data/integer_itinerary_diagnostics_row233_147_B20_C32_minarc24.csv

uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 233,147 \
  --cap-bits 22 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --floor-gate 0.2 \
  --green-gate 1.0 \
  --mass-delay-gate 0.27 \
  --quotient-spread-gate 8.0 \
  --progress-every 1000000 \
  --output working_data/integer_itinerary_diagnostics_row233_147_B22_C32_minarc24.csv
```

Outputs:

- `working_data/integer_itinerary_diagnostics_row233_147_B20_C32_minarc24.csv`
- `working_data/integer_itinerary_diagnostics_row233_147_B22_C32_minarc24.csv`

Result:

| row | cap | starts | matches | floor top | Green q50/top | mass-delay q50/top | quotient-spread min/top |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `20` | `1,048,575` | `0` | - | - | - | - |
| $(233,147)$ | `22` | `4,194,303` | `4` | `0.074` | `3.799/3.800` | `0.449/0.468` | `9.847/16.886` |

The decomposition analyzer was also extended with a parity arc-sigma gate.

Representative runs:

```bash
uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_diagnostics_row233_147_B22_C32_minarc24.csv \
  --quotient-spread-gate 10.0 \
  --mass-delay-gate 0.3 \
  --floor-gate 0.2 \
  --green-gate 1.0 \
  --parity-sigma-gate 1.2

uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_diagnostics_row89_56_B20_C16_minarc12.csv \
  working_data/integer_itinerary_diagnostics_row145_91_B20_C24_minarc16.csv \
  working_data/integer_itinerary_diagnostics_row233_147_B22_C32_minarc24.csv \
  --quotient-spread-gate 5.0 \
  --mass-delay-gate 0.27 \
  --floor-gate 0.55 \
  --green-gate 1.0 \
  --parity-sigma-gate 1.0
```

Read:

```text
At (233,147), the forced suffix language is nearly empty at cap 22 and has no
high-floor survivors.  In the combined data, low parity fluctuation has no
counterexamples to floor/Green damage under the tested gates.
```

This is the first evidence that parity may become a simplifying coordinate at
larger rows, even though it was too weak as a standalone explanation in the
small-row mechanism read.

### Row $(233,147)$, Cap $B=24$

The cap was raised to get a larger high-row sample.

Command:

```bash
uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 233,147 \
  --cap-bits 24 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --floor-gate 0.2 \
  --green-gate 1.0 \
  --mass-delay-gate 0.3 \
  --quotient-spread-gate 10.0 \
  --progress-every 2000000 \
  --output working_data/integer_itinerary_diagnostics_row233_147_B24_C32_minarc24.csv
```

Output:

- `working_data/integer_itinerary_diagnostics_row233_147_B24_C32_minarc24.csv`

Result:

| starts | matched | floor q50/q90/top | Green q50/q90/top | mass-delay q50/q90/top | arc-sigma q50/q90/top | quotient-spread q50/q90/top |
|---:|---:|---:|---:|---:|---:|---:|
| `16,777,215` | `62` | `0.088/0.175/0.186` | `3.505/3.924/3.987` | `0.451/0.460/0.470` | `1.306/1.618/1.638` | `13.492/16.886/21.677` |

Selected records:

| selected record | start | floor | Q | Green | delay | arc sigma | q spread |
|---|---:|---:|---:|---:|---:|---:|---:|
| top floor | `14934241` | `0.186` | `7.095` | `2.425` | `0.392` | `1.271` | `12.696` |
| top Q | `6899327` | `0.072` | `7.104` | `3.797` | `0.449` | `1.638` | `16.886` |
| top danger | `11298998` | `0.177` | `7.096` | `2.499` | `0.417` | `0.819` | `8.543` |

Pressure gates had zero high-floor survivors even at floor gate `0.20`.

Parity analyzer:

```bash
uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_diagnostics_row233_147_B24_C32_minarc24.csv \
  --quotient-spread-gate 10.0 \
  --mass-delay-gate 0.3 \
  --floor-gate 0.2 \
  --green-gate 1.0 \
  --parity-sigma-gate 1.2

uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_diagnostics_row233_147_B24_C32_minarc24.csv \
  --quotient-spread-gate 10.0 \
  --mass-delay-gate 0.3 \
  --floor-gate 0.15 \
  --green-gate 1.5 \
  --parity-sigma-gate 1.0
```

Read:

```text
Both parity-gated analyses have zero counterexamples to
"low parity fluctuation -> floor/Green damage."  The top danger record has
low arc-sigma 0.819, but it already has floor 0.177 and Green loss 2.499.
```

Mechanism update:

```text
The simplest proof target is now a parity-phase dichotomy.

large suffix fluctuation:
  direct AB balance / Green damage

low suffix fluctuation:
  balanced word, but the forced integer itinerary selects the wrong phase;
  wrong phase creates Green/floor damage.
```

### Phase Proxy: Active-Well Displacement

To make "wrong phase" measurable, `tools/probe_integer_itinerary_diagnostics.py`
was updated to record `green_well_distance_fraction`: the normalized cyclic
distance between the word's active lower-envelope wells and the AB active
wells.

Command:

```bash
uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 233,147 \
  --cap-bits 24 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --floor-gate 0.2 \
  --green-gate 1.0 \
  --mass-delay-gate 0.3 \
  --quotient-spread-gate 10.0 \
  --progress-every 4000000 \
  --output working_data/integer_itinerary_phase_row233_147_B24_C32_minarc24.csv
```

Output:

- `working_data/integer_itinerary_phase_row233_147_B24_C32_minarc24.csv`

Result:

| starts | matched | floor q50/q90/top | Green loss q50/q90/top | well distance q50/q90/top | arc sigma q50/q90/top |
|---:|---:|---:|---:|---:|---:|
| `16,777,215` | `62` | `0.088/0.175/0.186` | `3.505/3.924/3.987` | `0.414/0.481/0.489` | `1.306/1.618/1.638` |

Selected records:

| selected record | floor | Green | well distance | delay | arc sigma | q spread |
|---|---:|---:|---:|---:|---:|---:|
| top floor | `0.186` | `2.425` | `0.433` | `0.392` | `1.271` | `12.696` |
| top Q | `0.072` | `3.797` | `0.266` | `0.449` | `1.638` | `16.886` |
| top danger | `0.177` | `2.499` | `0.481` | `0.417` | `0.819` | `8.543` |

Analyzer runs:

```bash
uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_phase_row233_147_B24_C32_minarc24.csv \
  --quotient-spread-gate 10.0 \
  --mass-delay-gate 0.3 \
  --floor-gate 0.2 \
  --green-gate 1.0 \
  --well-distance-gate 0.1 \
  --parity-sigma-gate 1.2

uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_phase_row233_147_B24_C32_minarc24.csv \
  --quotient-spread-gate 10.0 \
  --mass-delay-gate 0.3 \
  --floor-gate 0.15 \
  --green-gate 1.5 \
  --well-distance-gate 0.1 \
  --parity-sigma-gate 1.0
```

Both runs had zero counterexamples to:

```text
low parity fluctuation -> phase/floor/Green damage.
```

Read:

```text
The low-fluctuation records are balanced but phase-displaced.  The active wells
are typically 0.4--0.5 cycles away from AB wells, which is exactly the wrong
phase mechanism predicted by the algebraic bridge.
```

### Mechanical Phase-Lock Probe

`tools/probe_integer_itinerary_phase_lock.py` was added to compare each forced
suffix against the finite mechanical phase family of the row slope.  This tests
whether the algebra should use exact mechanical suffixes or a coarser balanced
strip.

Command:

```bash
uv run python tools/probe_integer_itinerary_phase_lock.py \
  --row 233,147 \
  --cap-bits 24 \
  --suffix-stop-deficit 32 \
  --progress-every 4000000 \
  --output working_data/integer_itinerary_phase_lock_row233_147_B24_C32.csv
```

Output:

- `working_data/integer_itinerary_phase_lock_row233_147_B24_C32.csv`

Result:

| records | nearest mechanical Hamming q50/q90/top | AB suffix Hamming q50/q90/top | mechanical phase distance q50/q90/top | residue distance bits | well distance q50/q90/top |
|---:|---:|---:|---:|---:|---:|
| `62` | `72/76/77` | `82.5/90/98` | `0.294/0.464/0.498` | `175/175/175` | `0.414/0.481/0.489` |

After adding discrepancy-strip center metrics:

| records | suffix strip range q50/q90/top | strip-center distance q50/q90/top | well distance q50/q90/top |
|---:|---:|---:|---:|
| `62` | `8.513/10.652/13.674` | `0.239/0.453/0.494` | `0.414/0.481/0.489` |

Joining this CSV to the parity diagnostics by start value gives:

| arc-sigma gate | count | strip-center distance min/q50/top | well-distance min/q50/top | top floor |
|---:|---:|---:|---:|---:|
| `1.0` | `11` | `0.094/0.309/0.464` | `0.442/0.472/0.489` | `0.177` |
| `1.2` | `27` | `0.041/0.247/0.491` | `0.193/0.451/0.489` | `0.177` |
| `1.4` | `46` | `0.026/0.247/0.494` | `0.142/0.442/0.489` | `0.186` |

Selected records:

| selected | floor | Green | well dist | phase dist | nearest H | AB H |
|---|---:|---:|---:|---:|---:|---:|
| top floor | `0.186` | `2.425` | `0.433` | `0.335` | `69` | `96` |
| top danger | `0.186` | `2.425` | `0.433` | `0.335` | `69` | `96` |

Read:

```text
The exact mechanical-word approximation is too rigid: nearest mechanical
Hamming distance is still large.  But the phase-lock signal is strong:
nearest mechanical phase is far from AB phase, and active wells are far from
AB active wells.
```

Proof implication:

```text
Use balanced-strip phase separation, not exact mechanical substitution.
The algebraic congruence remains the right lock:

3^{s_B}R + A_B == 2^B r_2(v) mod 2^{B+L},

but the low-fluctuation side should be modeled by interval-discrepancy
corridors / phase arcs rather than Hamming closeness to v_theta.
```

Refined read:

```text
The discrepancy-strip center is a useful algebraic proxy, but active-well /
Green phase is stronger.  Some low-fluctuation records have modest strip-center
distance while still having large active-well displacement and low floor.
```

Mechanism formulation:

```text
The proof-facing phase should be active-well Green phase.

1. High floor + low Green should imply active-well stability:
   W(w) remains close to W(AB).

2. Forced integer itinerary + low parity fluctuation should imply active-well
   displacement:
   W(w) moves away from W(AB).

3. Therefore forced low-fluctuation suffixes cannot be high-floor / low-Green.
```

This makes the phase story intrinsic to the lower-envelope profile.  Mechanical
phase and discrepancy-strip center remain explanatory proxies, but
`green_well_distance_fraction` is the sharper theorem-coordinate.

### Direct Active-Well Bridge Test

The decomposition analyzer was extended with the direct implication:

```text
low parity fluctuation -> active-well displacement.
```

Runs:

```bash
uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 145,91 \
  --cap-bits 20 \
  --suffix-stop-deficit 24 \
  --min-arc-length 16 \
  --output working_data/integer_itinerary_phase_row145_91_B20_C24_minarc16.csv

uv run python tools/probe_integer_itinerary_diagnostics.py \
  --row 89,56 \
  --cap-bits 20 \
  --suffix-stop-deficit 16 \
  --min-arc-length 12 \
  --output working_data/integer_itinerary_phase_row89_56_B20_C16_minarc12.csv
```

Representative analyzer commands:

```bash
uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_phase_row89_56_B20_C16_minarc12.csv \
  --floor-gate 0.55 \
  --green-gate 1.0 \
  --well-distance-gate 0.1 \
  --parity-sigma-gate 1.0

uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_phase_row145_91_B20_C24_minarc16.csv \
  --floor-gate 0.3 \
  --green-gate 1.0 \
  --well-distance-gate 0.1 \
  --parity-sigma-gate 1.2

uv run python tools/analyze_integer_itinerary_decomposition.py \
  working_data/integer_itinerary_phase_row233_147_B24_C32_minarc24.csv \
  --floor-gate 0.2 \
  --green-gate 1.0 \
  --well-distance-gate 0.1 \
  --parity-sigma-gate 1.2
```

Result:

| dataset | parity gate | well gate | low-parity count | counterexamples to active-well displacement | counterexamples to phase/floor/Green damage |
|---|---:|---:|---:|---:|---:|
| $(89,56)$, $B=20$ | `1.0` | `0.1` | `1428` | `295` | `0` |
| $(145,91)$, $B=20$ | `1.2` | `0.1` | `113` | `15` | `0` |
| $(233,147)$, $B=24$ | `1.2` | `0.1` | `27` | `0` | `0` |

Read:

```text
The pure active-well displacement implication is too strong in small rows.
But every low-parity counterexample to active-well displacement already pays
through floor/Green damage.  In the high-row sample, the direct active-well
displacement implication holds cleanly.
```

Proof target:

```text
low parity fluctuation
  -> active-well displacement OR floor/Green damage.

Then argue that in the asymptotic/high-row regime the active-well displacement
branch is the dominant clean mechanism.
```

### Shadow-Phase Bridge Probe

The algebraic bridge was sharpened by the exact identity available on a
zero-address suffix.  Since both $X_j$ and $q_j$ follow the same branch
recurrence there,

```math
X_{B+t}=q_{B+t}+P_t(X_B-q_B),
\qquad
P_t=\frac{3^{S_t}}{2^t}.
```

This says the Green profile is the integer quotient itinerary plus a
multiplicative discrepancy shadow.  The low-discrepancy phase should therefore
be visible in the minima of $P_t$.

Run:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 \
  --cap-bits 24 \
  --suffix-stop-deficit 32 \
  --min-arc-length 24 \
  --parity-sigma-gate 1.2 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B24_C32.csv
```

Result:

| subset | count | active-to-shadow q50/q90/top | shadow-to-AB q50/q90/top |
|---|---:|---:|---:|
| all | `62` | `0.000/0.202/0.227` | `0.444/0.489/0.494` |
| arc sigma $\le1.2$ | `27` | `0.000/0.133/0.227` | `0.459/0.489/0.494` |

Read:

```text
The shadow minima are far from the AB wells, roughly half a cycle away, while
the active wells of forced records are often exactly on or near the shadow
minima.  This gives a concrete algebraic bridge:

zero address tail
  -> shared affine recurrence
  -> multiplicative shadow phase
  -> Green troughs away from AB phase.
```

This is cleaner than carrying small-row exception alternatives inside the
main theorem.  The asymptotic proof target is now a limiting phase-set
separation for the shadow minima inside the low-discrepancy strip.

Follow-up inspection of the phase positions adds an important refinement.  The
AB active well is at index `86`, phase `0.369`.  In the low-sigma subset, the
shadow-minimum phase is usually near `0.83--0.86`, almost opposite AB, but a
few records have shadow minima closer to AB.  They are not dangerous:

| gate | records | shadow-near-AB records | top floor among shadow-near-AB |
|---|---:|---:|---:|
| arc sigma $\le1.2$ | `27` | `6` | `0.131` |
| arc sigma $\le1.2`, floor $\ge0.15$ | `11` | `0` | - |

So the phase-set theorem should be conditional on still being in the dangerous
AB cell:

```text
forced integer itinerary
  + low discrepancy
  + sufficiently high AB floor / low Green loss
  -> shadow minima separated from AB wells.
```

The shadow-near-AB records are evidence for the complementary damage branch,
not counterevidence to the main exclusion route.

### Symbolic Shadow Identity Certificate

The exact algebraic identities behind the shadow-phase bridge are now checked
by `tools/certify_integer_itinerary_shadow_identity.py`.

Run:

```bash
uv run python tools/certify_integer_itinerary_shadow_identity.py --max-length 10
```

Output:

```text
zero-address quotient reduction residuals: (0, 0)
one-step branch difference residuals: (0, 0)
composition residual failures: 0
```

Certified identities:

```text
ell_j = 0  ->  q_{j+1} = C_{w_j}(q_j)
C_b(X) - C_b(q) = ((1 + 2b) / 2) (X - q)
X_{B+t} - q_{B+t} = (3^{S_t} / 2^t) (X_B - q_B)
```

This certifies the algebraic bridge.  It does not certify the asymptotic
phase-set separation; that remains the main theorem to prove.

### Shadow Phase-Set Separation Gate Analysis

`tools/analyze_shadow_phase_separation.py` was added to analyze CSVs from
`tools/probe_integer_itinerary_shadow_phase.py`.  It measures the proof-facing
quantities:

```text
d(S_J(w), W_A)     shadow-to-AB separation
d(W(w), S_J(w))   active-well localization near the shadow
F_A(w)            AB floor
G_A(w)            Green loss
```

High-row run:

```bash
uv run python tools/analyze_shadow_phase_separation.py \
  working_data/integer_itinerary_shadow_phase_row233_147_B24_C32.csv \
  --parity-sigma-gate 1.2 \
  --floor-gates 0.1 0.13 0.15 0.18 \
  --green-gates 1.0 1.5 2.5 3.0 \
  --min-shadow-separation 0.25 \
  --max-active-shadow 0.25
```

Key high-row result:

| gate | count | shadow-to-AB min/q50/top | active-to-shadow min/q50/top | separation failures | localization failures |
|---|---:|---:|---:|---:|---:|
| low sigma | `27` | `0.082/0.459/0.494` | `0.000/0.000/0.227` | `6` | `0` |
| low sigma + floor $\ge0.13$ | `13` | `0.193/0.468/0.489` | `0.000/0.000/0.000` | `2` | `0` |
| low sigma + floor $\ge0.15$ | `11` | `0.442/0.472/0.489` | `0.000/0.000/0.000` | `0` | `0` |
| low sigma + floor $\ge0.15$, Green $\le2.5$ | `3` | `0.481/0.485/0.489` | `0.000/0.000/0.000` | `0` | `0` |

Read:

```text
At row (233,147), the phase-set separation is clean in the remaining
dangerous/high-floor cell.  Active wells are exactly localized at the shadow
minima in the relevant gates, and shadow minima are nearly half a cycle from
AB wells.
```

Comparison rows:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 145,91 \
  --cap-bits 20 \
  --suffix-stop-deficit 24 \
  --min-arc-length 16 \
  --parity-sigma-gate 1.2 \
  --output working_data/integer_itinerary_shadow_phase_row145_91_B20_C24.csv

uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 89,56 \
  --cap-bits 20 \
  --suffix-stop-deficit 16 \
  --min-arc-length 12 \
  --parity-sigma-gate 1.0 \
  --output working_data/integer_itinerary_shadow_phase_row89_56_B20_C16.csv
```

Small-row read:

```text
Rows (89,56) and (145,91) still contain shadow-near-AB records under some
high-floor gates.  They are not the asymptotic pattern:

- (89,56) has the known edge survivor: floor 0.505, Green 0.986,
  shadow-to-AB 0.101.
- (145,91) has top floor 0.312, Green 1.681, shadow-to-AB about 0.17.

These are finite-front or transition-row phenomena.  The row (233,147) data
is the first clean separation regime.
```

Current narrowed proof/test target:

```text
Show that there exists a row threshold N and constants eta, f, g, sigma > 0
such that for all n >= N in the near-neutral family:

forced zero address on J
  + arc sigma <= sigma
  + F_A(w) >= f
  + G_A(w) <= g
  -> d(S_J(w), W_A) >= eta
     and d(W(w), S_J(w)) <= eta/3.
```

The next probe should test one larger row or vary caps on $(233,147)$ to see
whether the minimum shadow separation in the dangerous cell stays bounded away
from zero.

### Cap Sweep And Higher-Row Check

Cap variation was run on row $(233,147)$:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 --cap-bits 22 --suffix-stop-deficit 32 \
  --min-arc-length 24 --parity-sigma-gate 1.2 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B22_C32.csv

uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 --cap-bits 23 --suffix-stop-deficit 32 \
  --min-arc-length 24 --parity-sigma-gate 1.2 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B23_C32.csv

uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 233,147 --cap-bits 25 --suffix-stop-deficit 32 \
  --min-arc-length 24 --parity-sigma-gate 1.2 \
  --output working_data/integer_itinerary_shadow_phase_row233_147_B25_C32.csv
```

Together with the previous $B=24$ run:

| cap | records | low-sigma records | top floor | low-sigma shadow phase read |
|---:|---:|---:|---:|---|
| `22` | `4` | `1` | `0.074` | sparse, separated |
| `23` | `13` | `5` | `0.177` | separated |
| `24` | `62` | `27` | `0.186` | separated after floor $\ge0.15$ |
| `25` | `189` | `92` | `0.191` | needs weaker $\eta$ or Green gate |

The $B=25$ cap admits a new top-floor record:

```text
start=27988635
floor=0.191
Green=2.386
shadow-to-AB=0.185
active-to-shadow=0.000
```

This is not a low-Green dangerous record, but it shows that $\eta=0.25$ is too
strong for a floor-only separation statement at larger caps.  Re-running the
combined $B=22..25$ analyzer with $\eta=0.15$ gives:

| gate | count | shadow-to-AB min/q50/top | active-to-shadow min/q50/top | separation failures |
|---|---:|---:|---:|---:|
| low sigma + floor $\ge0.15$ | `41` | `0.185/0.468/0.494` | `0.000/0.000/0.288` | `0` |
| low sigma + floor $\ge0.15$, Green $\le2.5$ | `9` | `0.185/0.485/0.494` | `0.000/0.000/0.000` | `0` |

Updated read:

```text
The row-separation statement should use a modest fixed separation constant
near eta=0.15--0.18, not eta=0.25, unless the Green gate is tightened.
The active-well localization remains very strong in the low-Green subcells.
```

Higher-row check:

```bash
uv run python tools/probe_integer_itinerary_shadow_phase.py \
  --row 466,294 \
  --cap-bits 24 \
  --suffix-stop-deficit 64 \
  --min-arc-length 40 \
  --parity-sigma-gate 1.2 \
  --output working_data/integer_itinerary_shadow_phase_row466_294_B24_C64.csv
```

Result:

```text
No matched low-entry records among 2^24 - 1 starts.
```

This is stronger than phase separation at that cap: the forced low-entry
language is empty.  To get phase data at this higher row, the cap must be
raised, but that becomes substantially more expensive.

### Shadow Basin Localization Diagnostic

The shadow-phase probe was extended to compute the exact suffix affine offsets
$H_t$ and the Lemma 1 basin scale

```math
R_H/X_B,
\qquad
R_H=\max_t H_t-\min_t H_t.
```

The exact localization criterion is:

```text
active wells lie in the (R_H + edge_n) / X_B thickening of the shadow-minimum
basin.
```

Regenerating $(233,147)$, $B=25$ gives:

| gate | count | log2 $R_H/X_B$ min/q50/q90/top | active-to-basin min/q50/top | basin-to-AB min/q50/top |
|---|---:|---:|---:|---:|
| low sigma | `92` | `-14.560/-5.858/-0.107/2.139` | `0.000/0.000/0.288` | `0.000/0.161/0.476` |
| low sigma + floor $\ge0.15$ | `29` | `-9.080/-8.058/-6.786/-4.322` | `0.000/0.000/0.288` | `0.142/0.180/0.275` |
| low sigma + floor $\ge0.15$, Green $\le2.5$ | `5` | `-9.080/-7.667/-6.572/-6.572` | `0.000/0.000/0.000` | `0.176/0.197/0.206` |

Read:

```text
R_H/X_B is not uniformly small over all low-sigma forced records, so Lemma 1
must be stated in the dangerous cell.  In the low-Green/high-floor subcell the
ratio is tiny, and active wells sit exactly in the shadow basin.
```

This supports the corrected Lemma 1 proof route:

```text
dangerous cell
  -> R_H/X_B small
  -> active wells in the shadow basin.
```

### Distributed Proof-Memo Corrections

Subagent proof memos sharpened the remaining proof obligations:

- **AB stability:** fixed row-uniform centered gap is false.  The AB gap scales
  like

  ```math
  \Gamma_A(\delta)/m_A\asymp c_\delta/n.
  ```

  Therefore active-well stability requires a centered Green defect
  $G_A^-(w)=O(1/n)$, not a fixed scalar Green-loss gate.

- **Shadow/AB separation:** the right statement is contrapositive:

  ```text
  forced low entry + low discrepancy + shadow near AB
    -> floor/Green damage.
  ```

  Shadow-near-AB records exist, but observed ones are damaged.

- **Fluctuation damage:** a $\sqrt{|I|}$ discrepancy excursion is too weak
  without the forced-itinerary constraint.  The valid branch should be a
  forced-itinerary Green-transport theorem, or a quantitative damage bound.

### 2026-06-17 Handoff To Centered-Envelope Log

This log has reached the point where the next work is no longer broad
closure-cocycle probing.  The active proof coordinate is the suffix-affine
identity

```math
X_{B+t}=P_tX_B+H_t,
```

with active-well localization controlled by

```math
\frac{R_H+\operatorname{edge}_n}{X_B}.
```

The next append-style log is `step3-centered-envelope-working-log.md`.  It began
with scale-transfer probes and has since sharpened to the direct
centered-envelope witness route.  Use it for new probes and algebra around:

- centered $G_A^-$ diagnostics at the AB $C/n$ scale;
- direct high-AB-ridge / low-word-height witnesses for $G_A^-(w)\gg1/n$;
- the word-near-trough challenge for forced integer-itinerary suffixes;
- lower bounds on $X_B$ and $R_H/X_B$ only as fallback scale-transfer
  localization tools.

Keep this older log as the historical record for entry-barrier,
triangular-address, and first shadow-phase probe development.
