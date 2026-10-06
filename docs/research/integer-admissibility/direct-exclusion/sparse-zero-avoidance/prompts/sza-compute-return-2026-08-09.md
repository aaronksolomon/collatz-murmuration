# Sparse Zero-Avoidance Compute Return

Date: 2026-08-09

Status: factual compute summary through the completed spectral, target-budget,
residual-tower, parity-seam, CRT/amplitude, adaptive-window, triangle, and
proper-witness rounds; no interpretation or strategic recommendation

Use with
[`ia-state-packet-11.md`](../../state-packets/ia-state-packet-11.md).
Packet 11 is current only through `SZA-R5`; the proved `SZA-R6` connector used
below is stated here. No repository access or prior chat is assumed.

## Compact Notation

Fix a coprime positive row

```math
n=u+z,
\qquad
0<z<u,
\qquad
D=2^n-3^u>1,
```

with lower-mechanical word

```math
a_t
=\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor
```

and normalized legal bridges

```math
\mathcal L_{u,z}
=\{L:L_0=L_u=0, L_{t+1}\le L_t+a_t, L_t\ge0\}.
```

Put

```math
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
\chi(L)=\sum_t\omega_t(1-2^{-L_t})\pmod D,
\qquad
r_*=\sum_t\omega_t\pmod D,
```

```math
Z_\chi(k)=\sum_{L\in\mathcal L_{u,z}}e^{2\pi i k\chi(L)/D}.
```

For every upward-addable cell $t$ of $L$, its exact obstruction charge is
$c_t(L)=\omega_t2^{-L_t-1}\pmod D$. Over all charge occurrences define

```math
E(k)=\mathbb E_c
\left\|\frac{kc}{D}\right\|_{\mathbb R/\mathbb Z}^2,
\qquad
R_{1/16}(k)=\Pr_c\left(
\left\|\frac{kc}{D}\right\|_{\mathbb R/\mathbb Z}\le\frac1{16}
\right).
```

For a frequency set $S\subseteq\{1,\ldots,D-1\}$, the target-budget
statistics are

```math
B_j(S)
=\frac{\sum_{k\in S}|Z_\chi(k)|^j}
{\sum_{k=1}^{D-1}|Z_\chi(k)|^j}
\quad(j=1,2),
\qquad
U(S^c)=\frac1D\sum_{k\notin S}|Z_\chi(k)|.
```

For a legal bridge of height $H$, `APS-R17` supplies terminal tower residual
$\mathbf q^{[H]}$. The proved `SZA-R6` connector states that
$\mathbf q^{[H]}=0$ on the height-minimal positive branch gives the positive
integral first-return circuit

```math
A_i x_{i+1}-B_i x_i=q_i^{\mathrm{FR}}>0,
\qquad
A_i=2^{p_i},
\qquad
B_i=3^{d_i},
\qquad
1\le x_i\le Y_{n,u,H},
```

with positive odd $x_i$. At a minimum entrance, an incoming block and an
outgoing block give one CRT class modulo $B_-A_+$. Their union is proper when
it omits at least one contracted arc.

For top rank three, a locally admitted central amplitude reconstructs
$x_{i-1},x_{i+1}$ on two arcs. The omitted-arc defect is

```math
\Delta_i(x_i)
=A_{i+1}x_{i-1}-B_{i+1}x_{i+1}-q_{i+1}^{\mathrm{FR}}.
```

## Computed

- Exhausted the legal obstruction histogram, full finite Fourier spectrum,
  upward-toggle supply, $E(k)$, and $R_{1/16}(k)$ on
  $(n,u)=(12,7),(13,8),(18,11),(21,13)$.
- Decomposed all nontrivial Fourier coefficients on those rows by energy
  quantile, fixed energy threshold, $B_1$, $B_2$, signed target contribution,
  and complement budget $U$.
- Constructed every canonical APS residual tower on the five strict
  cycle-facing rows $(8,5)$ through $(23,14)$; tested the real first-hit gate,
  dyadic suffix divisibility, and terminal residual zero.
- Classified the three depth-one dyadic survivors by terminal boundary, APS
  mismatch, zero corridors, seam charge, cokernel order, and proper zero
  subsums.
- On six rows through held-out $(27,17)$, computed source-side first-return
  arcs, certified $\lfloor Y_{n,u,H}\rfloor$ by rational root isolation, and
  applied adjacent CRT/amplitude gates. Rank one and two were solved by their
  exact full contracted circuits.
- On every first-stage survivor of rank at least four, selected one
  maximal-modulus proper asymmetric window per possible minimum. On rank
  three, enumerated every local amplitude and its exact omitted-edge defect.
- On the four surviving high-rank objects, enumerated every individual proper
  two-sided window and recorded one empty-window witness per covered possible
  minimum. Candidate classes from distinct windows were not intersected.

## Exact Statistics

### Fourier Spectrum And Toggle Supply

| $(n,u)$ | $D$ | legal bridges | mean / max upward supply | residue collisions | $\max_{k\ne0}|Z_\chi(k)|/N$ | $\operatorname{corr}(|Z|,-E)$ |
|---:|---:|---:|---:|---:|---:|---:|
| $(12,7)$ | 1,909 | 66 | 2.182 / 4 | 0 | 0.837542 | 0.576447 |
| $(13,8)$ | 1,631 | 99 | 2.333 / 4 | 0 | 0.480822 | 0.557612 |
| $(18,11)$ | 84,997 | 1,768 | 3.529 / 6 | 0 | 0.484939 | 0.526109 |
| $(21,13)$ | 502,829 | 9,690 | 4.200 / 7 | 2 pairs | 0.385638 | 0.508865 |

On both held-out rows, all top-sixteen nontrivial coefficients lie in the
lowest five percent of $E(k)$, and their median $R_{1/16}(k)$ exceeds the
row-wide ninety-fifth percentile. No row has $\chi(L)=r_*$. 

### Target Budget

All `591,362` nontrivial coefficients were included.

| $(n,u)$ | lowest 5%: $B_1/B_2$ | density for 90% $L^2$ | density for 90% $L^1$ | $E\le0.045$: density / $B_2$ / $U$ |
|---:|---:|---:|---:|---:|
| $(12,7)$ | 0.138 / 0.324 | 0.653 | 0.817 | 0.04507 / 0.3106 / 5.392 |
| $(13,8)$ | 0.130 / 0.286 | 0.640 | 0.815 | 0.03926 / 0.2708 / 6.464 |
| $(18,11)$ | 0.162 / 0.427 | 0.573 | 0.798 | 0.00991 / 0.2335 / 26.218 |
| $(21,13)$ | 0.171 / 0.468 | 0.538 | 0.793 | 0.00452 / 0.2083 / 58.925 |

For the energy prefixes capturing ninety percent of $L^2$, the complement
budgets $U$ are respectively `1.301`, `1.585`, `6.970`, and `16.453`.

### Residual Tower And APS Seam Classification

| $(n,u,z)$ | positive towers | maximum $H$ | real-gate survivors | $2\mid\mathbf q^{[H]}$ | $4\mid\mathbf q^{[H]}$ | terminal hits |
|---:|---:|---:|---:|---:|---:|---:|
| $(8,5,3)$ | 6 | 2 | 6 | 0 | 0 | 0 |
| $(13,8,5)$ | 98 | 4 | 98 | 0 | 0 | 0 |
| $(18,11,7)$ | 1,767 | 6 | 1,767 | 2 | 0 | 0 |
| $(21,13,8)$ | 9,689 | 7 | 9,689 | 1 | 0 | 0 |
| $(23,14,9)$ | 35,529 | 8 | 35,529 | 0 | 0 | 0 |

Each of the three even terminal residuals is
$2\boldsymbol\delta$, where $\boldsymbol\delta$ has six alternating nonzero
$\pm1$ coordinates and zero total sum. Their APS mismatch ranks are
`6,6,9`; longest zero corridors are `5,5,4`; seam charges are
$-65,25,914$; cokernel order is $D$ in all three cases; proper zero-subsum
counts are `0,0,1`.

### CRT/Amplitude And Adaptive Proper Windows

| $(n,u)$ | positive bridges | rank $1$--$2$ | rank $\ge3$ | adjacent survivors | rank-three survivors | rank-$\ge4$ adaptive inputs | maximal-window survivors |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $(8,5)$ | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| $(13,8)$ | 98 | 94 | 4 | 1 | 1 | 0 | 0 |
| $(18,11)$ | 1,767 | 1,648 | 119 | 19 | 15 | 4 | 0 |
| $(21,13)$ | 9,689 | 8,807 | 882 | 188 | 96 | 92 | 0 |
| $(23,14)$ | 35,529 | 32,509 | 3,020 | 439 | 313 | 126 | 0 |
| $(27,17)$ | 312,454 | 276,367 | 36,087 | 14,256 | 7,486 | 6,770 | 4 |

All `319,431` rank-one/two exact contracted circuits have nonintegral entrance
amplitudes. Across the 6,992 adaptive inputs, all `29,983` selected proper
window moduli exceed the certified cap. Four objects survive the selected
maximal window; the all-proper-window witness audit covers three of them and
leaves one object with one uncovered possible minimum.

### Rank-Three Defects

- Rank-three bridges: `7,911`.
- Local amplitude candidates: `86,864`.
- Zero omitted-edge defects: `0`.
- Defect signs: `84,798` positive; `2,066` negative.
- Directed exponent signatures: `26` across the six rows.
- Directed exact source signatures: `7,911`.
- Exact gcd histogram:

  ```math
  \#\gcd(|\Delta|,D)
  =\{1:68{,}953, 5:16{,}809, 11:1, 71:889,
  79:7, 355:203, 14{,}303:2\}.
  ```

All negative defects occur on $(27,17)$.

## Selected Cases

- Residual-tower survivor on $(18,11,7)$, ordinal `124`:

  ```math
  L=(0,0,0,0,1,1,0,0,0,0,1),
  \qquad
  \mathbf q^{[H]}=(-2,0,0,0,0,0,2,-2,2,-2,2).
  ```

  APS mismatch rank `6`, zero corridor `5`, seam charge $-65$, no proper zero
  subsum.

- Residual-tower survivor on $(21,13,8)$, ordinal `1605`: height `4`, APS
  mismatch rank `9`, zero corridor `4`, seam charge $914$, one proper zero
  subsum.

- The four maximal-window survivors on $(27,17)$ are:

  | ordinal | $H$ | rank | entrance | radii $(r,s)$ | pinned $x$ |
  |---:|---:|---:|---:|---:|---:|
  | 12,522 | 1 | 4 | 6 | $(1,2)$ | 2,359 |
  | 19,468 | 2 | 4 | 11 | $(2,1)$ | 251 |
  | 178,539 | 2 | 5 | 11 | $(3,1)$ | 2,683 |
  | 193,367 | 2 | 4 | 6 | $(1,2)$ | 2,359 |

- The all-proper-window witness audit covers ordinals `12522`, `178539`, and
  `193367`. Ordinal `19468` has bridge

  ```math
  L=(0,0,0,0,1,0,1,2,2,2,0,1,2,1,2,1,2,0),
  ```

  height `2`, top rank `4`, and one uncovered possible minimum at entrance
  `11`. Every individual proper two-sided window at that entrance has a
  nonempty necessary amplitude set. Its full contracted circuit is
  nonintegral.

## Artifacts / Boundary

- Spectral and target-budget records:
  [`spectral round`](../../../../../working_data/sparse_zero_avoidance/sza_spectral_supply_round_20260808.md),
  [`target-budget round`](../../../../../working_data/sparse_zero_avoidance/sza_target_budget_round_20260808.md).
- Tower and seam records:
  [`tower round`](../../../../../working_data/sparse_zero_avoidance/sza_residual_tower_round_20260808.md),
  [`seam round`](../../../../../working_data/sparse_zero_avoidance/sza_parity_seam_round_20260808.md).
- CRT and adaptive records:
  [`CRT/amplitude round`](../../../../../working_data/sparse_zero_avoidance/sza_crt_amplitude_round_20260808.md),
  [`adaptive/triangle round`](../../../../../working_data/sparse_zero_avoidance/sza_adaptive_window_triangle_round_20260809.md),
  [`proper-witness table`](../../../../../working_data/sparse_zero_avoidance/sza_proper_window_witnesses_20260809_witnesses.csv).
- Preregistrations, exact commands, logs, checkpoints, raw CSV/JSONL records,
  and focused test files are linked from those round manifests.
- Exact integer or rational arithmetic was used for bridge, tower, CRT,
  amplitude, defect, and cap-floor certification. Fourier transforms used the
  checked numerical conventions stated in the spectral preregistration.
- Exhaustive claims apply only to the displayed finite rows. The Fourier
  optimizer was not part of SZA. No all-row cancellation, tower
  transversality, triangle-defect nonvanishing, proper-window exclusion, or
  positive-cycle exclusion is asserted here.
