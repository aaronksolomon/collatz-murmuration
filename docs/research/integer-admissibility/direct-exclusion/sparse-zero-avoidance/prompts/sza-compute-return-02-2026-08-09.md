# Sparse Zero-Avoidance Compute Return 02

Date: 2026-08-09

Status: factual continuation through completed Spikes G--I; no interpretation
or strategic recommendation

## 1. Common Setting

Fix a coprime positive row

```math
n=u+z,
\qquad
0<z<u,
\qquad
D=2^n-3^u>1,
```

with lower-mechanical increments $a_t$, normalized legal bridges
$L\in\mathcal L_{u,z}$, rooted weights $\omega_t$, obstruction $\chi(L)$,
target $r_*$, and Fourier coefficient

```math
Z_\chi(k)
:=\sum_{L\in\mathcal L_{u,z}}
e^{2\pi i k\chi(L)/D}.
```

For a bridge of height $H$, set

```math
k_H:=[k2^{-H}]_D,
\qquad
R_t^{(k_H)}:=\operatorname{cent}_D(k_H\omega_t),
```

```math
x_t^{(k_H)}:=\frac{R_t^{(k_H)}}D,
\qquad
\mathbf d^{(k_H)}:=\mathsf A^T\mathbf x^{(k_H)}\in\mathbb Z^u.
```

A cyclic dual-zero corridor $I=[p,q)$ satisfies
$d_{t+1}^{(k_H)}=0$ for $t\in I$. Its seam is the unique integer
$h_I^\vee$ satisfying

```math
R_p^{(k_H)}=3^{|I|}h_I^\vee,
\qquad
R_q^{(k_H)}=2^{N_I}h_I^\vee,
\qquad
N_I:=\sum_{t\in I}(a_t+1).
```

For each bridge, the canonical `SZA-R7` cube is indexed by

```math
\mathcal A(L)
:=\{t\in\{1,\ldots,u-1\}:g_{t-1}(L)>0\},
\qquad
g_t(L):=a_t+L_t-L_{t+1},
```

and has vertices $L^\sigma=L+\sigma$ for
$\sigma\in\{0,1\}^{\mathcal A(L)}$.

For a contracted first-return circuit

```math
A_jx_{j+1}-B_jx_j=c_j,
\qquad
\prod_jA_j=2^n,
\qquad
\prod_jB_j=3^u,
```

the normalized proper-window holonomy is

```math
\mathcal H_p
:=A_I\Delta_S
=Dx_p-Q_p.
```

## 2. Spike G — Height-Stratified Dual Spectrum

### 2.1 Exact Selection And Computation

The exhaustive input rows were

```math
(n,u)\in\{(12,7),(13,8),(18,11),(21,13)\}.
```

For each row, the selected nonzero-frequency set was the union of:

1. the sixteen largest $|Z_\chi(k)|$;
2. the sixteen largest target-normalized real contributions; and
3. the sixteen smallest target-normalized real contributions.

Ties were broken by increasing $k$. For every selected $k$, every occupied
height $H$, and every bridge $L$ in that height stratum, the probe computed
$k_H$, $mathbf d^{(k_H)}$, support, the first longest cyclic dual-zero
corridor, its seam $h_I^\vee$, and the height-stratified target contribution.
It checked exactly

```math
k(\chi(L)-r_*)
\equiv
\sum_tR_t^{(k_H)}q_t^{\mathrm{snap}}(L)
\pmod D.
```

### 2.2 Full Row Statistics

| $(n,u)$ | selected $k$ | heights | $(k,H)$ pairs | distinct dual words | distinct nonzero seams | max support | max zero corridor | exact checks | failures |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $(12,7)$ | 36 | 5 | 180 | 142 | 46 | 7 | 5 | 2,376 | 0 |
| $(13,8)$ | 42 | 5 | 210 | 172 | 42 | 7 | 5 | 4,158 | 0 |
| $(18,11)$ | 36 | 7 | 252 | 192 | 34 | 10 | 8 | 63,648 | 0 |
| $(21,13)$ | 40 | 8 | 320 | 236 | 16 | 10 | 10 | 387,600 | 0 |

Total exact pairing checks: `457,782`. Total failures: `0`.

The exact support-size histograms were

```math
\begin{array}{c|l}
(12,7)&\{2:16,3:24,4:82,5:34,6:16,7:8\}\cr
(13,8)&\{2:2,3:18,4:86,5:54,6:26,7:24\}\cr
(18,11)&\{2:4,3:18,4:60,5:70,6:38,7:38,8:14,9:8,10:2\}\cr
(21,13)&\{2:2,3:12,4:72,5:78,6:64,7:38,8:40,9:8,10:6\}.
\end{array}
```

The exact longest-zero-corridor histograms were

```math
\begin{array}{c|l}
(12,7)&\{0:8,1:46,2:56,3:42,4:24,5:4\}\cr
(13,8)&\{1:42,2:74,3:56,4:26,5:12\}\cr
(18,11)&\{1:14,2:20,3:46,4:50,5:52,6:40,7:20,8:10\}\cr
(21,13)&\{3:18,4:42,5:60,6:64,7:66,8:48,9:18,10:4\}.
\end{array}
```

### 2.3 Largest Height-Stratified Contributions

For the sixteen $(k,H)$ strata of largest absolute target contribution:

| $(n,u)$ | share of summed stratum magnitudes | distinct seams | seam values |
|---:|---:|---:|---|
| $(12,7)$ | 0.2778 | 6 | $\{-10,-2,-1,1,2,10\}$ |
| $(13,8)$ | 0.2189 | 6 | $\{-5,-2,-1,1,2,5\}$ |
| $(18,11)$ | 0.2460 | 6 | $\{-5,-2,-1,1,2,5\}$ |
| $(21,13)$ | 0.2116 | 6 | $\{-7,-2,-1,1,2,7\}$ |

## 3. Spike H — Seam-Conditioned Canonical Cubes

### 3.1 Frozen Domain And Quantities

For each row, the sixteen $(k,H)$ strata in Section 2.3 were frozen before
any cube statistic was computed. For every height-$H$ base bridge $L$, the
entire canonical cube $C(L)$ was enumerated.

On the distinct covered vertex set $V$, put

```math
m(v):=\#\{L:v\in C(L)\},
\qquad
e_k(v):=e^{2\pi i k\chi(v)/D},
```

```math
Z_{\mathrm{dir}}:=\sum_{v\in V}e_k(v),
\qquad
Z_L^{\mathrm{cube}}:=\sum_{v\in C(L)}e_k(v),
```

```math
Q_{\mathrm{cube}}
:=\left(\sum_L|Z_L^{\mathrm{cube}}|^2\right)^{1/2},
```

```math
B_{\mathrm{inv}}
:=\sum_L\left|
\sum_{v\in C(L)}\frac{e_k(v)}{m(v)}
\right|.
```

For deterministic first-base ownership $o(v)$, also put

```math
B_{\mathrm{own}}
:=\sum_L\left|
\sum_{v:o(v)=L}e_k(v)
\right|.
```

The exact partition identity tested numerically was

```math
\sum_L\sum_{v\in C(L)}\frac{e_k(v)}{m(v)}
=Z_{\mathrm{dir}}.
```

All `64` identities passed.

### 3.2 Full Aggregation Statistics

Every range below is minimum / median / maximum across the sixteen frozen
strata on the indicated row.

| $(n,u)$ | base cubes | cube vertices with multiplicity | distinct vertices | mean multiplicity | maximum multiplicity |
|---:|---:|---:|---:|---:|---:|
| $(12,7)$ | 23 / 33 / 33 | 140 / 140 / 180 | 41 / 41 / 48 | 3.4146 / 3.4146 / 3.7500 | 8 / 8 / 16 |
| $(13,8)$ | 35 / 45 / 45 | 226 / 226 / 300 | 58 / 58 / 68 | 3.8966 / 3.8966 / 4.4118 | 12 / 12 / 16 |
| $(18,11)$ | 596 / 735 / 735 | 5,980 / 12,440 / 12,440 | 748 / 1,162 / 1,162 | 7.9947 / 10.7057 / 10.7057 | 32 / 64 / 64 |
| $(21,13)$ | 3,465 / 3,743 / 3,743 | 70,402 / 70,402 / 109,764 | 4,862 / 4,862 / 5,904 | 14.4800 / 14.4800 / 18.5915 | 128 / 128 / 128 |

| $(n,u)$ | mean cube dimension | mean phase energy | mean $1/16$ exceptions |
|---:|---:|---:|---:|
| $(12,7)$ | 2.0000 / 2.0000 / 2.8696 | 0.003293 / 0.041856 / 0.074459 | 0.1818 / 0.6364 / 1.2727 |
| $(13,8)$ | 2.2222 / 2.2222 / 2.9714 | 0.045470 / 0.077999 / 0.089277 | 0.6222 / 1.1270 / 1.6286 |
| $(18,11)$ | 3.1577 / 3.8857 / 3.8857 | 0.009065 / 0.060965 / 0.096658 | 0.1577 / 0.7327 / 1.4707 |
| $(21,13)$ | 4.0099 / 4.0099 / 4.7498 | 0.037776 / 0.081441 / 0.111111 | 0.3366 / 0.6428 / 1.5403 |

| $(n,u)$ | $|Z_{\mathrm{dir}}|/Q_{\mathrm{cube}}$ | $B_{\mathrm{inv}}/|Z_{\mathrm{dir}}|$ | $B_{\mathrm{own}}/|Z_{\mathrm{dir}}|$ | partition error |
|---:|---:|---:|---:|---:|
| $(12,7)$ | 0.9751 / 1.2174 / 1.4789 | 1.0726 / 1.2886 / 1.4838 | 1.0498 / 1.2906 / 1.4710 | 0 / $3.97\times10^{-15}$ / $1.82\times10^{-14}$ |
| $(13,8)$ | 0.6048 / 1.0293 / 1.4467 | 1.2610 / 1.5780 / 2.6091 | 1.1788 / 1.6447 / 3.1408 | $8.88\times10^{-16}$ / $7.16\times10^{-15}$ / $1.82\times10^{-14}$ |
| $(18,11)$ | 1.3554 / 1.6524 / 1.9485 | 1.3148 / 1.4873 / 1.6583 | 1.1297 / 1.4649 / 2.0110 | $1.40\times10^{-13}$ / $4.04\times10^{-13}$ / $1.36\times10^{-12}$ |
| $(21,13)$ | 1.8336 / 2.1233 / 2.6566 | 1.3962 / 1.5532 / 1.8172 | 1.3431 / 1.6288 / 2.1008 | $1.78\times10^{-12}$ / $5.17\times10^{-12}$ / $1.14\times10^{-11}$ |

The corresponding absolute minimum / median / maximum values were

| $(n,u)$ | $|Z_{\mathrm{dir}}|$ | raw overlapping-cube magnitude | $Q_{\mathrm{cube}}$ | $B_{\mathrm{inv}}$ | $B_{\mathrm{own}}$ |
|---:|---:|---:|---:|---:|---:|
| $(12,7)$ | 20.1128 / 25.3405 / 42.8724 | 68.1167 / 106.084 / 167.527 | 16.1774 / 23.4391 / 38.7634 | 27.9007 / 33.5937 / 46.6190 | 27.7739 / 33.6588 / 46.3210 |
| $(13,8)$ | 16.6061 / 29.3484 / 33.7845 | 66.3680 / 107.994 / 182.395 | 20.2628 / 26.5625 / 40.2969 | 36.9652 / 43.3814 / 51.3144 | 34.3367 / 47.9635 / 60.2101 |
| $(18,11)$ | 479.995 / 532.683 / 648.461 | 4,279.36 / 5,469.65 / 8,561.59 | 246.338 / 312.900 / 477.379 | 631.084 / 764.153 / 1,075.33 | 542.246 / 765.579 / 1,060.14 |
| $(21,13)$ | 1,849.31 / 2,205.14 / 2,778.14 | 24,872.2 / 35,683.3 / 48,223.3 | 739.488 / 1,144.25 / 1,306.47 | 3,008.56 / 3,538.10 / 4,017.78 | 2,907.95 / 3,653.51 / 4,466.99 |

## 4. Spike I — Proper-Window Gluing And Holonomy

### 4.1 Ordinal 19,468

The exact input was

```math
(n,u)=(27,17),
\qquad
D=5{,}077{,}565,
\qquad
H=2,
\qquad
m_{\mathrm{top}}=4,
```

```math
L=(0,0,0,0,1,0,1,2,2,2,0,1,2,1,2,1,2,0),
```

with ordinal $19{,}468$, entrance $11$, and cap $7{,}053$.

All three proper two-sided windows were enumerated. Their exact amplitude
sets and moduli were

| backward radius | forward radius | modulus | amplitude set |
|---:|---:|---:|---|
| 1 | 1 | 1,944 | $\{251,4139\}$ |
| 1 | 2 | 15,552 | $\{251\}$ |
| 2 | 1 | 12,754,584 | $\{251\}$ |

Thus

```math
\bigcap_W\mathcal X_W=\{251\}.
```

The common amplitude reconstructs

```math
(x_0,x_1,x_2,x_3)=(263,251,283,319),
```

with exact arc-defect vector

```math
(0,0,0,26244).
```

The full rooted holonomy is

```math
\mathcal H
=408146688
=15552\cdot26244,
```

```math
\gcd(15552,D)=1,
\qquad
\gcd(26244,D)=1,
\qquad
\gcd(\mathcal H,D)=1.
```

### 4.2 Complete Stored Rank-Three Panel

The finite domain contained:

```math
7{,}911\text{ rank-three bridges},
\qquad
86{,}864\text{ locally admitted amplitudes},
```

over

```math
(n,u)\in
\{(13,8),(18,11),(21,13),(23,14),(27,17)\}.
```

For every local candidate, the probe independently composed the full rooted
circuit and checked

```math
A_I\Delta_S=Dx_p-Q_p.
```

Statistics:

- normalization identities checked: `86,864`;
- identity failures: `0`;
- nonunit $A_I$ modulo $D$: `0`;
- zero normalized holonomies: `0`;
- positive omitted-edge defects: `84,798`;
- negative omitted-edge defects: `2,066`, all on $(27,17)$;
- directed exponent signatures: `26`;
- directed exact source signatures: `7,911`.

The exact gcd distribution was

| $\gcd(D,\mathcal H_p)$ | count |
|---:|---:|
| 1 | 68,953 |
| 5 | 16,809 |
| 11 | 1 |
| 71 | 889 |
| 79 | 7 |
| 355 | 203 |
| 14,303 | 2 |

## 5. Interesting Exact Cases

1. **Unique common proper-window amplitude.** Ordinal $19{,}468$ has three
   individually nonempty proper-window sets whose intersection is exactly
   $\{251\}$; the reconstructed amplitudes satisfy three arcs and leave the
   single defect $26{,}244$ on the fourth arc.
2. **Primitive full holonomy at ordinal 19,468.** Its rooted holonomy and
   normalized omitted-edge defect are both coprime to $D$.
3. **Unique gcd-$11$ rank-three case.** Ordinal $1{,}047$ on $(18,11)$,
   central amplitude $155$, has
   $\gcd(D,\mathcal H_p)=11$ and additive order $7{,}727$.
4. **Two gcd-$14{,}303$ cases.** Ordinal $198{,}163$ on $(27,17)$, central
   amplitudes $1{,}403$ and $5{,}291$, has additive order $355$ in both
   cases.
5. **Dominant seam alphabets.** Each row's sixteen largest
   height-stratified contributions use exactly six longest-corridor seam
   values. Every row includes $\pm1$ and $\pm2$; the remaining pair is
   row-dependent as displayed in Section 2.3.

## 6. Arithmetic, Numerical, And Scope Boundary

- Bridge legality, centered residuals, dual words, corridor seams, APS
  residual pairing, proper-window progressions, amplitudes, arc defects,
  holonomies, gcds, and additive orders used exact integer arithmetic.
- The prior full spectra and target contributions used the checked numerical
  Fourier convention from the earlier SZA spectral round.
- Canonical-cube phases and aggregation statistics used floating complex
  evaluation. The exact inverse-multiplicity identity was checked numerically;
  the rowwise maximum errors are displayed in Section 3.2.
- Frequency selection was frozen before the Spike G dual statistics. Spike H
  strata were frozen from Spike G before cube statistics were computed.
- Exhaustive claims apply only to the displayed finite rows and stored finite
  populations.
- No all-row dual-language compression, cube-overlap bound, Fourier
  cancellation theorem, holonomy nonvanishing theorem, terminal-tower
  exclusion, or positive-cycle exclusion is asserted by these computations.

## 7. Artifact Provenance

- `working_data/sparse_zero_avoidance/sza_height_dual_spectrum_round_20260809.md`
- `working_data/sparse_zero_avoidance/sza_seam_conditioned_cubes_round_20260809.md`
- `working_data/sparse_zero_avoidance/sza_window_gluing_holonomy_round_20260809.md`
- `working_data/sparse_zero_avoidance/sza_height_dual_*_20260809_*`
- `working_data/sparse_zero_avoidance/sza_seam_cubes_*_20260809_*`
- `working_data/sparse_zero_avoidance/sza_window_gluing_holonomy_20260809_*`
- `working_data/sparse_zero_avoidance/sza_rank_three_holonomy_20260809_*`

The preregistrations, detached launchers, logs, streaming checkpoints, raw
CSV/JSONL files, and focused tests are retained under the same SZA workspace
and output prefixes.
