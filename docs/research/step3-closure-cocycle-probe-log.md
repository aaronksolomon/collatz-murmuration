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
