# SZA Legal Spectrum And Toggle Supply — Preregistration

Date: 2026-08-08

Status: preregistered initial computation round; no outcome at registration

Governing direction:
[`sparse-zero-avoidance-directions.md`](./sparse-zero-avoidance-directions.md)

## 1. Decision Target

This round jointly spikes `SZA-D1`--`SZA-D3` by asking whether the normalized
legal language has a reproducible bulk cancellation mechanism and whether its
largest twisted-spectrum coefficients are accompanied by independently
defined legal-toggle resonance.

The round does not test positive-cycle exclusion. A finite zero target count
is expected calibration and is not itself a research result.

## 2. Exact Population And Obstruction

For a coprime positive row $n=u+z$, use the normalized legal bridges

```math
\mathcal L_{u,z}
=\left\{L:
L_0=L_u=0,
\quad
L_{t+1}\le L_t+a_t,
\quad
L_t\in\mathbb Z_{\ge0}
\right\},
```

where

```math
a_t=\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor.
```

Put

```math
D=2^n-3^u,
\qquad
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
M_{u,z}=\sum_t\omega_t.
```

The declared obstruction and closure target are

```math
\chi(L)
:=\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=\sum_t\omega_t(1-2^{-L_t})\pmod D,
\qquad
r_*:=M_{u,z}\pmod D.
```

By `CRF-R4`, $\chi(L)=r_*$ is exactly the rooted-loss integer-admissibility
congruence on this normalized legal population.

The exact first atlas rows are

```math
(n,u)\in\{(12,7),(13,8),(18,11),(21,13)\}.
```

The first execution is a calibration pilot on $(12,7)$ and $(13,8)$. Rows
$(18,11)$ and $(21,13)$ enter only after direct enumeration, Fourier
orientation, target inversion, and transfer checks pass on the pilot.

## 3. Preregistered Toggle Supply

For $L\in\mathcal L_{u,z}$ define the upward-addable phase set

```math
A_+(L)
:=\{t\in\{1,\ldots,u-1\}:L+e_t\in\mathcal L_{u,z}\}.
```

Equivalently, $t\in A_+(L)$ exactly when the incoming legal gap

```math
g_{t-1}=a_{t-1}+L_{t-1}-L_t
```

is positive. Every subset $S\subseteq A_+(L)$ is jointly legal, because the
new gaps are $g_j+\mathbf1_S(j)-\mathbf1_S(j+1)$. Hence

```math
\{L+\mathbf1_S:S\subseteq A_+(L)\}
```

is an exact additive legal Boolean cube. Its phase-$t$ obstruction charge is

```math
c_t(L)
=\chi(L+e_t)-\chi(L)
=\omega_t2^{-L_t-1}\pmod D.
```

The initial supply statistic is the rigorous lower-bound dimension

```math
m_+(L):=|A_+(L)|,
```

not the unknown maximum dimension over all possible legal cube
parameterizations.

## 4. Preregistered Spectrum And Resonance Diagnostics

Use the positive-exponent convention

```math
Z_\chi(k)=\sum_{L\in\mathcal L_{u,z}}
e^{2\pi i k\chi(L)/D}.
```

For every $1\le k<D$, record:

1. $|Z_\chi(k)|/N_{u,z}$;
2. the target-phased summand
   $e^{-2\pi i kr_*/D}Z_\chi(k)$;
3. the additive order $D/\gcd(k,D)$;
4. the occurrence-weighted minimum toggle phase distance;
5. the occurrence-weighted resonant fraction
   ```math
   R_{1/16}(k)
   :=\Pr_c\left(
   \left\|\frac{kc}{D}\right\|_{\mathbb R/\mathbb Z}\le\frac1{16}
   \right);
   ```
6. the occurrence-weighted toggle phase energy
   ```math
   E(k):=\mathbb E_c
   \left\|\frac{kc}{D}\right\|_{\mathbb R/\mathbb Z}^2.
   ```

The charge law in items 4--6 counts every occurrence of every charge
$c_t(L)$ over all $L$ and $t\in A_+(L)$.

The declared diagnostic outliers are the sixteen largest nontrivial values of
$|Z_\chi(k)|/N_{u,z}$, ordered by decreasing magnitude and then increasing
$k$. This top-sixteen rule discovers candidate structure; it does not define
a major arc. Any classifier suggested by the pilot must be frozen and tested
on held-out rows before it can enter the target-budget spike.

## 5. Exact Checks

Each completed row must satisfy:

1. $|\mathcal L_{u,z}|=n^{-1}\binom nu$;
2. histogram counts sum to $N_{u,z}$;
3. Fourier inversion at $r_*$ agrees with the exact target count;
4. conjugate symmetry holds within the declared floating-point tolerance;
5. the $(z+1)$-state twisted transfer agrees with the histogram transform at
   $k=0,1,D-1$ and at the three largest nontrivial outliers; and
6. every recorded toggle set passes direct joint-legality checks in focused
   tests.

## 6. Decision Rule

The round supports continued Fourier work only if the held-out rows show both:

1. reproducible cancellation away from a small score-defined frequency
   family; and
2. a stable relationship between large coefficients and low toggle phase
   energy, high resonant fraction, small additive order, or another
   preregistered short certificate.

The elementary Boolean-cube bulk mechanism is weakened if typical
$m_+(L)$ does not grow or if outlier mass is concentrated on a large legal
subpopulation with negligible upward cube supply. The elementary major/minor
route is weakened if held-out outliers remain numerous, high-complexity, and
unpredicted by frozen scores.

Whatever the outcome, the exact legal residue, spectrum, toggle, and transfer
records remain a calibration dataset for the competing residual-tower route.

## 7. Held-Out Classifier Addendum

Date frozen: 2026-08-08, after the two pilot rows and before either held-out
row was inspected.

The pilot outcome supplies one deliberately simple row-relative classifier:

```math
\mathcal M_{0.05}
:=\left\{k\in\{1,\ldots,D-1\}:
E(k)\text{ is in the lowest }5\%\text{ of nontrivial frequencies}\right\}.
```

Ties at the empirical fifth percentile are included. On each pilot row, all
sixteen declared spectral outliers lie in $\mathcal M_{0.05}$. The frozen
primary held-out prediction is therefore

```math
\{k:\operatorname{rank}_{|Z|}(k)\le16\}\subseteq\mathcal M_{0.05}.
```

The frozen secondary rank prediction is that the median $R_{1/16}(k)$ among
the top sixteen lies at or above the row's ninety-fifth percentile over all
nontrivial frequencies.

For each held-out row, report top-sixteen recall in $\mathcal M_{0.05}$, the
median and maximum outlier energy against the row's energy quantiles, the
secondary resonant-fraction rank, and the full magnitude--negative-energy
correlation. Conjugate frequencies remain separate members under the original
top-sixteen definition; an additional sign-pair-collapsed report may be made
but cannot replace the preregistered statistic.

This classifier is only a falsification device. A row-relative family
containing five percent of all frequencies is not yet a viable major arc;
continued success would motivate testing whether its density can shrink with
$D$ while retaining the outliers.
