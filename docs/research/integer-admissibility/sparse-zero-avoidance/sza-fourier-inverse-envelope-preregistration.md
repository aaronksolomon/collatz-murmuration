# SZA Full Fourier Inverse-Envelope Preregistration

Date: 2026-08-09

Status: preregistered active Spike J; no Spike-J output inspected at
registration

Governing direction:
[`Directions 02`](./directions/sza-directions-02.md)

## 1. Structural Question

Does a large height-stratified target contribution force the bounded dual
seam certificate in `SZA-R14`?

For every occupied height $H$, compute

```math
Z_H(k)
:=
\sum_{\substack{L\in\mathcal L_{u,z}\\\operatorname{ht}(L)=H}}
e^{2\pi i k(\chi(L)-r_*)/D},
\qquad
1\le k\le D-1.
\tag{J1}
```

Put $k_H=[k2^{-H}]_D$. For every maximal zero corridor $I$ of
$\mathbf d^{(k_H)}$, record

```math
c_I(k,H):=(s_I,|h_I^\vee|),
\qquad
s_I:=u-|I|,
\tag{J2}
```

and retain the coordinatewise-minimal Pareto frontier
$\mathcal P(k,H)$.

For every threshold $(S,K)$ below, define

```math
\operatorname{Cert}_{S,K}(k,H)
\iff
\exists(s,h)\in\mathcal P(k,H):s\le S,\ h\le K,
\tag{J3}
```

```math
E_H(S,K)
:=
\max_{\substack{k\ne0\\\neg\operatorname{Cert}_{S,K}(k,H)}}
|Z_H(k)|,
\tag{J4}
```

```math
\mathfrak M_H(S,K)
:=
\frac{
\sum_{k\ne0}|Z_H(k)|
\mathbf1_{\neg\operatorname{Cert}_{S,K}(k,H)}
}{
\sum_{k\ne0}|Z_H(k)|
}.
\tag{J5}
```

Empty maxima are recorded as zero.

## 2. Immutable Input And Panel Split

The immutable inputs are the completed exact bridge tables:

Calibration:

- `sza_spectral_supply_pilot_20260808_bridges.csv`, rows $(12,7)$ and
  $(13,8)$.

Held out until the calibration selection file is written:

- `sza_spectral_supply_heldout_18_11_20260808_bridges.csv`, row $(18,11)$;
- `sza_spectral_supply_heldout_21_13_20260808_bridges.csv`, row $(21,13)$.

All paths are under `working_data/sparse_zero_avoidance/`. No new bridge is
enumerated, sampled, rejected, or added during Spike J.

## 3. Frozen Threshold Grid

Use the full Cartesian grid

```math
S\in\{1,2,3,4\},
\qquad
K\in\{1,2,4,8,16,32\}.
\tag{J6}
```

The grid is identical on all rows and heights. A certificate must come from
a nonempty maximal zero corridor; frequencies with no dual zero remain
uncertified for every grid point.

## 4. Calibration Selection And Held-Out Decision

For a row, normalize the envelope by its unrestricted nonzero-frequency
maximum at each height and put

```math
e_{n,u}(S,K)
:=\max_H
\frac{E_H(S,K)}{\max_{k\ne0}|Z_H(k)|},
\tag{J7}
```

```math
m_{n,u}(S,K)
:=
\frac{\sum_H\sum_{k\ne0}|Z_H(k)|
\mathbf1_{\neg\operatorname{Cert}_{S,K}(k,H)}}
{\sum_H\sum_{k\ne0}|Z_H(k)|}.
\tag{J8}
```

A threshold qualifies on a row exactly when

```math
e_{n,u}(S,K)\le\frac12,
\qquad
m_{n,u}(S,K)\le\frac1{10}.
\tag{J9}
```

The calibration threshold is the lexicographically least qualifying pair in
the order of increasing $S$, then increasing $K$, that qualifies on both
calibration rows. The selection file is written before held-out inputs are
opened. If no pair qualifies, record `no_calibration_threshold` and still run
the held-out grid as a falsification audit.

The simple bounded-seam inverse mechanism is supported on this finite panel
only if a calibration threshold exists and on both held-out rows it satisfies
J9. It is sharply falsified on this panel if no calibration threshold exists,
or if the frozen threshold has on either held-out row

```math
e_{n,u}(S,K)>\frac34
\quad\text{or}\quad
m_{n,u}(S,K)>\frac14.
\tag{J10}
```

All other outcomes are intermediate. No finite outcome proves or disproves
an asymptotic inverse theorem outside the tested threshold family.

## 5. Arithmetic And Symmetry

The legal residue histograms and all dual words, corridors, seams, gcds, and
frequency maps are exact integers. The spectra are evaluated by NumPy
double-precision FFT. Conjugacy is checked numerically, while only
$1\le k\le(D-1)/2$ is stored and each such frequency receives weight two in
counts and $L^1$ masses. Every reported maximum retains its frequency
witness. Direct Fourier sums on deterministic small fixtures and the existing
full-spectrum magnitudes are used as numerical checks.

## 6. Durable Outputs

Each panel writes during execution:

- append-only per-frequency certificate frontiers;
- append-only progress and envelope-witness events;
- atomic checkpoints containing arguments, counters, current row/frequency,
  current worst cases, and partial mass accumulators;
- final per-height envelope CSV and per-row statistic CSV;
- a factual Markdown summary.

The calibration additionally writes the frozen threshold-selection JSON
before the held-out launcher begins.

## 7. Detached Execution

- calibration session: `sza_fourier_envelope_cal_20260809`;
- held-out session: `sza_fourier_envelope_hold_20260809`;
- launcher: `tools/run_sza_fourier_inverse_envelope_20260809.zsh`;
- log: `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_20260809.log`;
- outputs: `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_*_20260809_*`.

Every run must follow the repository streaming, checkpoint, heartbeat,
no-overwrite, and detached-session rules.
