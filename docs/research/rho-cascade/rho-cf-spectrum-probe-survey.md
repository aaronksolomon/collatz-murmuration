# Rho CF Spectrum Probe Survey

Probe series exploring the bridge between the cascade characteristic function
and modular divisibility $P(D \mid \rho)$.  All results here are negative or
boundary-setting except the AP singleton theorem, which is exact.

## Setup

For row $(n, u)$ with $D = 2^n - 3^u > 0$, the density of cycle candidates is

$$
P(D \mid \rho) = \frac{1}{D} \sum_{k=0}^{D-1} \hat{\mu}(k/D),
\qquad \hat{\mu}(\xi) = \mathbb{E}_b[e^{2\pi i \xi \rho(b)}]
$$

where $b$ ranges over the $\binom{n}{u}$ fixed-weight binary words and $\rho(b)$
is the cascade numerator.  The CF vector $\hat{\mu}(k/D)$ is computed exactly
via the right-to-left cascade DP; see `tools/probe_rho_cf_spectrum.py`.

The five probes below used rows $(6,3)$ through $(21,13)$ with $D$ up to
$\sim$500 K.

---

## 1. Gaussian / moment approximation failure (`probe_rho_moment_density`)

For all tested rows $\sigma_\rho / D \gg 1$ (range 0.9–43).  The Gaussian
CF approximation

$$
P_{\text{Gauss}}(D \mid \rho) \approx \frac{1}{D}
$$

always predicts the uniform density.  The Edgeworth correction (skewness +
kurtosis) also collapses to $1/D$ because the Gaussian envelope
$e^{-2\pi^2 k^2 \sigma^2 / D^2}$ is astronomically small at every $k \ge 1$
before the cumulant corrections can act.

**Conclusion:** the algebraic obstruction ($P = 0$ for zero rows) is
completely invisible to the moment distribution.  Moments are the wrong lens.

---

## 2. Subgroup coset structure (`probe_rho_cf_subgroup`)

For prime $D$, the group $(\mathbb{Z}/D\mathbb{Z})^*$ acts on the non-trivial
characters $k = 1, \ldots, D-1$.  If $|\hat{\mu}(k/D)|$ were constant on
cosets of some subgroup $H$, the obstruction would carry a coset symmetry.

Tested all subgroups of $(\mathbb{Z}/D\mathbb{Z})^*$ for $(6,3)$ and $(8,5)$.
The order-3 subgroup $\{1,3,9\} \pmod{13}$ is motivated by cascade
coefficients $3^m \bmod 13$ cycling with period 3.

**Outcome:** no proper non-trivial subgroup (order $> 2$) explains the magnitude
pattern; max within-coset variation $\gg 0$ for every candidate.  The
order-2 subgroup $\{1, D-1\}$ trivially passes via conjugate symmetry (real
$\rho$, not a structural result).

**Conclusion:** $|\hat{\mu}|$ does not have coset symmetry.  If any group
symmetry exists, it must be in the phases, not magnitudes.

---

## 3. Per-$k$ detail and orbit classification (`probe_rho_cf_kdetail`)

Classified each $k = 1, \ldots, D-1$ by whether it lies in the multiplicative
orbit $\langle 2 \rangle$ or $\langle 3 \rangle$ mod $D$ (cascade generators).

For $(8,5)$, $D = 13$: $\langle 2 \rangle$ has order 12 (all of
$(\mathbb{Z}/13\mathbb{Z})^*$); $\langle 3 \rangle = \{1,3,9\}$ has order 3.
Mean $|\hat{\mu}|$ in orbit $\langle 3 \rangle$: 0.1234 vs. overall mean 0.114.
Small elevation, not significant.

**Conclusion:** cascade-generator orbits carry no detectably elevated CF mass.
The spectrum is not concentrated at the frequencies most "visible" to the
cascade arithmetic.

---

## 4. RMS $\times \sqrt{D}$ scaling (`probe_rho_cf_scaling`)

Parseval's identity gives

$$
\text{rms}^2 \equiv \frac{1}{D-1} \sum_{k=1}^{D-1} |\hat{\mu}(k/D)|^2
= \frac{D}{D-1} \Pr[\rho \equiv \rho' \pmod{D}] - \frac{1}{D-1}
$$

Under uniform heuristic $\rho \bmod D \sim \text{Uniform}$, collision
probability $\approx 1/D$ and $\text{rms} \approx 1/\sqrt{D}$, so
$\text{rms} \times \sqrt{D} \approx 1$.

Across 14 rows ($D = 13$ to $D = 502{,}829$):

| row | D | rms×√D | zero? |
|---|---:|---:|:---:|
| (8,5) | 13 | 0.45 | Y |
| (16,10) | 6,487 | 0.91 | Y |
| (6,3) | 37 | 1.03 | N |
| (13,8) | 1,631 | 1.05 | Y |
| (21,13) | 502,829 | 1.52 | Y |
| (19,11) | 347,141 | 2.09 | Y |

Values range 0.45–2.09 with no monotone trend and no separation between zero
and open rows.  Parseval verified to $< 10^{-17}$ throughout.

**Conclusion:** $\text{rms} \times \sqrt{D}$ is not a useful discriminant.
The two sub-1 cases ((8,5) and (16,10)) are small-$D$ rows and likely finite-$D$
artefacts.

---

## 5. Peak phase across rows (`probe_cf_peak_phase`)

For each row, recorded $\arg(\hat{\mu}(k^*/D))/\pi$ where $k^* =
\arg\max_{k \ge 1} |\hat{\mu}(k/D)|$.

Zero rows: $+0.88$, $+0.84$, $+0.65$, $+0.98$, $-0.77$, $+0.82$, $-0.80$,
$-0.91$, $-0.67$, $-0.95$.

Open rows: $+0.23$, $-0.25$, $-0.81$.

No clustering near $0$, $\pm\tfrac{1}{2}$, or $\pm 1$.  Conjugate symmetry
holds exactly: phase at $D - k^*$ is $-$ phase at $k^*$ for all rows.

**Conclusion:** peak phase is unstructured and does not separate zero from open
rows.

---

## 6. AP singleton theorem (`probe_singleton_algebraic`)

**Algebraic identity.**  For an arithmetic-progression word with 1-bit
positions $\{a, a+2, \ldots, a+2(u-1)\}$ in row $(n, u)$:

$$
\rho_{\text{AP}}(a) = 2^a \cdot (4^u - 3^u).
$$

When $n = 2u$: $D = 4^u - 3^u$, so $\rho_{\text{AP}}(a) = 2^a \cdot D \equiv 0
\pmod{D}$ and the rational fixed point is $X_0 = 2^a \in \mathbb{Z}$.

**These are the trivial $\{1,2\}$ cycle words.**  The two AP words in row
$(2u, u)$ — one for $a=0$ and one for $a=1$ — correspond exactly to the
known trivial cycle $1 \leftrightarrow 2$:

- $a = 0$: word $(1,0)^u$, fixed point $x = 1$.  Trajectory: $1 \xrightarrow{T_1} 2
  \xrightarrow{T_0} 1 \xrightarrow{T_1} \cdots$.  This is the trivial cycle.
- $a = 1$: word $(0,1)^u$, fixed point $x = 2$.  Trajectory: $2 \xrightarrow{T_0} 1
  \xrightarrow{T_1} 2 \xrightarrow{T_0} \cdots$.  Same cycle, different starting
  point.

The rows $(6,3)$, $(10,5)$, $(12,6)$ ("non-zero rows" in the tables above)
are exactly the $n = 2u$ rows, and their two "cycle words" are both trivial.
This is consistent with the Poisson null model — it is not a structural
exception.

For $n < 2u$ (e.g. $(8,5)$, $(13,8)$): no valid AP singletons fit in the word
length.  For $n > 2u$: $\rho_{\text{AP}}(a) = 2^a(4^u - 3^u) < 2^a \cdot D$,
so $D \nmid \rho_{\text{AP}}(a)$.

This explains the elevated rms-ratio in the singleton subclass: those two words
are pinned at residue zero (a fixed algebraic identity, not a cascade signal),
pulling the non-zero-residue variance slightly below the uniform prediction.

---

## Summary Table

| Probe | Finding | Class |
|---|---|---|
| Gaussian/moment density | Gaussian predicts $1/D$; exact is 0 for zero rows | Negative |
| Subgroup coset structure | No coset symmetry in $|\hat{\mu}|$ | Negative |
| Orbit $\langle 2 \rangle$/$\langle 3 \rangle$ at each $k$ | No concentration at generator orbits | Negative |
| RMS $\times \sqrt{D}$ scaling | No discriminant between zero and open rows | Negative |
| Peak phase across rows | Random; no clustering by row class | Negative |
| AP singleton theorem | $\rho_{\text{AP}}(a) = 2^a \cdot D$ for $n = 2u$ | **Exact** |
| Residue equidistribution | rms $\approx 1/\sqrt{C(n,u)}$; occupancy $\approx 1-e^{-C/D}$ | **Quantitative** |

---

## 7. Quantitative random-behavior results (`probe_rho_cf_scaling`, `probe_rho_residue_histogram`)

Two quantitative formulas fit the full 14-row dataset consistently.

### 7a. CF variance = random-phase noise floor

Under the null model that each of the $C = \binom{n}{u}$ words lands on an
independent uniform random residue in $\mathbb{Z}/D\mathbb{Z}$, the expected
squared CF magnitude at any non-trivial $k$ is $1/C$, giving

$$
\text{rms} = \sqrt{\frac{1}{D-1}\sum_{k=1}^{D-1}|\hat\mu(k/D)|^2} \approx
\frac{1}{\sqrt{C(n,u)}}
$$

Observed ratio rms$_{\text{obs}}$ / $(1/\sqrt{C})$ across all rows:

| row | D | zero? | $C(n,u)$ | rms$_\text{obs}$ | $1/\sqrt{C}$ | ratio |
|---|---:|:---:|---:|---:|---:|---:|
| (8,5) | 13 | Y | 56 | 0.12436 | 0.13363 | 0.931 |
| (11,6) | 1319 | Y | 462 | 0.04166 | 0.04652 | 0.895 |
| (13,8) | 1631 | Y | 1287 | 0.02589 | 0.02787 | 0.929 |
| (15,9) | 13085 | Y | 5005 | 0.01358 | 0.01414 | 0.961 |
| (16,9) | 45853 | Y | 11440 | 0.00894 | 0.00935 | 0.956 |
| (16,10) | 6487 | Y | 8008 | 0.01126 | 0.01117 | 1.008 |
| (19,11) | 347141 | Y | 75582 | 0.00355 | 0.00364 | 0.976 |
| (21,13) | 502829 | Y | 203490 | 0.00215 | 0.00222 | 0.970 |
| (6,3) | 37 | N | 20 | 0.16956 | 0.22361 | 0.758 |
| (10,5) | 781 | N | 252 | 0.05597 | 0.06299 | 0.889 |
| (12,6) | 3367 | N | 924 | 0.03024 | 0.03290 | 0.919 |

Zero rows: ratio 0.895–1.008 (mean $\approx 0.96$).
Open rows: systematically lower (0.76–0.92); the elevated $r=0$ mass reduces
the non-zero-residue variance.

The slight systematic deficit below 1.0 for zero rows arises because the
excluded $r=0$ class absorbs some probability mass, pulling the collision
probability marginally below the $1/D$ uniform prediction.

### 7b. Poisson coupon-collector occupancy

The fraction of residue classes $r \in \{1, \ldots, D-1\}$ that receive at
least one word follows the coupon-collector formula for uniform random draws:

$$
\text{occupied fraction} \approx 1 - e^{-C/D}
$$

| row | $C/D$ | $1-e^{-C/D}$ | observed |
|---|---:|---:|---:|
| (8,5) | 4.31 | 0.987 | 1.000 |
| (11,6) | 0.350 | 0.295 | 0.324 |
| (13,8) | 0.789 | 0.546 | 0.568 |
| (16,9) | 0.249 | 0.221 | 0.230 |
| (16,10) | 1.234 | 0.709 | 0.704 |
| (19,11) | 0.218 | 0.196 | 0.200 |
| (21,13) | 0.405 | 0.333 | 0.341 |

Maximum discrepancy: 3 percentage points across all 14 rows.

### 7c. Interpretation

Both formulas are consistent with a single null model:
**the $C(n,u)$ values $\rho(b) \bmod D$ behave like independent uniform draws
from $\mathbb{Z}/D\mathbb{Z}$**, with no residue-class preferences from the
cascade structure — except for the exact algebraic constraint that $r=0$ is
forbidden for zero rows.

This is a negative-but-quantitative result.  It says the cascade does not
"aim" at any residue class: the ρ values land on residues as if by chance,
and the only non-random feature is the exact exclusion of $r=0$ for zero rows,
which is precisely the algebraic obstruction and no more.  The randomness
extends to the CF spectrum (rms at the noise floor), the residue occupancy
(Poisson coverage), and the distribution shape (Gaussian moments, no subgroup
symmetry, no phase clustering).

The residue distribution for the (8,5) zero row — the only row where
$C(n,u)/D > 1$ and chi-squared testing is valid — fails to reject uniform on
$\{1,\ldots,12\}$ ($\chi^2 = 5.3$, 11 d.f., $p \approx 0.9$), consistent with
the Poisson model.

---

## 8. Extended equidistribution at scale (`probe_rho_equidistribution`)

This multi-hour probe extends the two quantitative formulas from §7 to three
larger exact rows (full CF and modular DP, $D$ up to 3.6 M) and to a sampling
regime reaching $n = 35$, $D \approx 2.97 \times 10^9$ — roughly
$6000\times$ beyond the prior full-DP ceiling.

### 8a. Full-DP at large rows

Three new zero rows, computed exactly:

| row | D | zero? | $C(n,u)$ | rms$_\text{obs}$ | $1/\sqrt{C}$ | ratio | parseval\_err |
|---|---:|:---:|---:|---:|---:|---:|---:|
| (22,13) | 2,599,981 | Y | 497,420 | 1.394e-3 | 1.418e-3 | 0.984 | 2.5e-21 |
| (23,14) | 3,605,639 | Y | 817,190 | 1.081e-3 | 1.106e-3 | 0.977 | 1.9e-21 |
| (24,15) | 2,428,309 | Y | 1,307,504 | 8.606e-4 | 8.745e-4 | 0.984 | 2.1e-22 |

All three ratios 0.977–0.984 continue the trend seen in §7a.  Parseval error
is below $3 \times 10^{-21}$, confirming numerical precision throughout.

Combined with §7a, the full-DP dataset now covers 17 rows ($D$ from 13 to
3.6 M) with rms ratio 0.895–1.008 (zero rows), consistently near 1.

### 8b. Sampling at rows up to $n = 35$

At rows where the exact DP is intractable, a random sample of $K$ words is
drawn (with $K \le C/5$ to maintain Poisson independence) and two statistics
are measured: Poisson occupancy and pairwise collision rate.

The historical run used Python 3.12 and the locked NumPy 2.4.4 sampler. For
each row separately, it initialized
`rng = np.random.default_rng(42)`, whose bit generator is PCG64; no generator
state was shared between rows. Word $j$ consumed exactly one call,

```math
(p_0^{(j)}<\cdots<p_{u-1}^{(j)})
:=
\operatorname{sort}
\bigl(
\texttt{rng.choice(n, u, replace=False)}
\bigr),
```

and then exact integer arithmetic computed
$\rho(b_j)\bmod D$. Thus words are sampled with replacement, while the $u$
positions within one word are sampled without replacement. For each row,
filter

```math
\{1{,}000,5{,}000,20{,}000,100{,}000,500{,}000\}
```

by $K\le\lfloor C/5\rfloor$, generate one stream through its largest retained
$K$, and evaluate every smaller $K$ on the corresponding prefix. The table
below reports the largest retained prefix for each row.

**Poisson occupancy** — fraction of distinct residues hit vs. $1 - e^{-K/D}$:

| row | D | $C(n,u)$ | K | occ\_obs | occ\_pred | err |
|---|---:|---:|---:|---:|---:|---:|
| (16,9) | 45,853 | 11,440 | 1 K | 2.05% | 2.16% | 0.11 pp |
| (19,11) | 347,141 | 75,582 | 5 K | 1.39% | 1.43% | 0.04 pp |
| (21,13) | 502,829 | 203,490 | 20 K | 3.74% | 3.90% | 0.16 pp |
| (22,13) | 2,599,981 | 497,420 | 20 K | 0.75% | 0.77% | 0.01 pp |
| (24,15) | 2,428,309 | 1,307,504 | 100 K | 3.89% | 4.03% | 0.14 pp |
| (27,17) | 5,077,565 | 8,436,285 | 500 K | 9.13% | 9.38% | 0.25 pp |
| (29,18) | 149,450,423 | 34,597,290 | 500 K | 0.33% | 0.33% | 0.00 pp |
| (32,20) | 808,182,895 | 225,792,840 | 500 K | 0.06% | 0.06% | 0.00 pp |
| (35,22) | 2,978,678,759 | 1,476,337,800 | 500 K | 0.02% | 0.02% | 0.00 pp |

Maximum error: **0.25 pp** at $(27,17)$, $K = 500{,}000$.  All other rows at
0.16 pp or below.  For rows $n \ge 29$ the occupancy at $K = 500{,}000$ is so
small ($\ll 1\%$) that the percentage rounds to 0.00 pp — the prediction is
exact to displayed precision.

**Collision rate** at large $K$ (where sampling noise is small) vs. predicted
$1/C + 1/D$:

| row | D | K | coll\_rate | pred | ratio |
|---|---:|---:|---:|---:|---:|
| (24,15) | 2,428,309 | 100 K | 1.147e-6 | 1.177e-6 | 0.975 |
| (27,17) | 5,077,565 | 500 K | 3.114e-7 | 3.155e-7 | 0.987 |
| (29,18) | 149,450,423 | 500 K | 3.440e-8 | 3.560e-8 | 0.966 |
| (32,20) | 808,182,895 | 500 K | 5.216e-9 | 5.666e-9 | 0.921 |
| (35,22) | 2,978,678,759 | 500 K | 9.760e-10 | 1.013e-9 | 0.963 |

Ratios at large $K$: 0.921–0.987.  Small-$K$ values show high variance (0–1.7)
due to integer noise (0–2 collisions observed); this is sampling artefact, not
structural signal.  The systematic slight deficit below 1.0 at large $K$
mirrors the rms deficit in §7a — both reflect the mild probability mass
absorbed by the $r = 0$ exclusion in zero rows.

### 8c. Statistical conclusion

Across **17 exact rows** ($D$ up to 3.6 M) and **9 sampled rows** ($D$ up to
$2.97 \times 10^9$, $n$ up to 35), every tested measure is consistent with a
single null model:

> **The $C(n,u)$ values $\rho(b) \bmod D$, as $b$ ranges over all
> fixed-weight binary words, are statistically indistinguishable from
> $C$ independent uniform draws from $\mathbb{Z}/D\mathbb{Z}$.**

The sole systematic deviation is the exact algebraic exclusion of $r = 0$
for zero rows — which is precisely the obstruction being studied and carries
no additional statistical structure.  The CF rms sits at the random-phase
noise floor ($1/\sqrt{C}$, ratio 0.895–1.008), the Poisson occupancy formula
is accurate to 0.25 pp, and the collision rate matches $1/C + 1/D$ to within
10% at large $K$ (the remainder attributable to finite-sample variance and
the $r = 0$ exclusion effect).

No deviation from this null model has been observed at any scale.

---

## 9. Scope, symmetry, and what the statistics cannot determine

This section records clarifications about the precise reach and limits of the
equidistribution result.  These are strong negative results in their own right.

### 9a. The CF analysis is symmetric across $D > 0$ and $D < 0$

The cascade numerator $\rho(b) > 0$ always.  The cycle equation $x = \rho / D$
gives positive or negative $x$ depending on the sign of $D$:

| $D$ | regime | example |
|---|---|---|
| $D > 1$ | positive cycle candidates | rows studied in §§1–8 |
| $D = 1$ | trivial boundary | row $(2,1)$: only solution is $x = 1$ |
| $D < 0$ | negative cycle candidates | row $(11,7)$: $D = -139$, contains $\{-17,\ldots\}$ |

The modular DP and CF analysis apply identically in all regimes by working
mod $|D|$.  The equidistribution probes (§§7–8) were run exclusively on
$D > 0$ rows, but there is no structural asymmetry; the same Poisson and
rms formulas would hold for $D < 0$ rows.

### 9b. $r = 0$ IS met for $D < 0$ rows

The statement that "$r = 0$ is algebraically excluded" is **not** a generic
property of the cascade.  It is a property of specific zero rows ($D > 0$,
count$(r=0)=0$).

For the row $(11,7)$ with $D = -139$, $|D| = 139$, $C(11,7) = 330$:

$$\frac{C}{|D|} = \frac{330}{139} \approx 2.37, \qquad
1 - e^{-C/|D|} \approx 91\%$$

The null model predicts that about 91\% of residues — including $r=0$ — are
occupied.  Each of the 7 odd elements of the negative cycle
$\{-17,-25,-37,-55,-41,-61,-91\}$ provides a word $b$ with $\rho(b) \equiv 0
\pmod{139}$, so count$(r=0) \geq 7$.  This is exactly what the equidistribution
predicts for a dense row; $r=0$ is unremarkable here.

The four known Collatz cycles fit the framework as follows:

| cycle | row $(n,u)$ | $D$ | $x = \rho/D$ |
|---|---|---|---|
| $\{1,2,4\}$ trivial | $(2,1)$ | $+1$ | $1$ — $D=1$ boundary, outside $D \ge 2$ scope |
| $\{-1,-2\}$ | $(1,1)$ | $-1$ | $-1$ — $D<0$ regime |
| $\{-5,-7,\ldots\}$ | $(3,2)$ | $-1$ | $-5$ — $D<0$ regime |
| $\{-17,-25,\ldots\}$ | $(11,7)$ | $-139$ | $-17$ — $D<0$ regime |

All four lie entirely outside the $D \geq 2$ positive-integer scope of this
probe series.

### 9c. The equidistribution does not make $r = 0$ statistically special

The equidistribution result assigns every residue class the same Poisson
probability $1 - e^{-C/|D|}$.  The null model makes no distinction between
$r = 0$ and any other residue.  The 4\% rms deficit (§§7a, 8a) is an
anti-clustering effect on **all** residues collectively — it does not single
out $r = 0$ as specifically avoided.

Consequently, the statistics cannot support the claim that $r = 0$ is
"more rare" than other residue values in a probabilistic sense.  What can be
said precisely is:

- **For computed zero rows** ($D > 0$, count$(r=0) = 0$ verified by exact DP):
  $r = 0$ is algebraically unreachable.  This is a finite, unconditional
  computation — it does not depend on the Collatz conjecture.
- **For open rows** (any $D$, count$(r=0) > 0$): $r = 0$ follows the same
  Poisson distribution as every other residue.  It is not rarer.
- **Across all rows**: the null model predicts $r = 0$ is hit with the same
  probability as any $r \neq 0$.  The equidistribution data confirm this to
  $\leq 0.25$ pp.

### 9d. What is and is not conditional on the Collatz conjecture

**Unconditional** (exact finite computation):
- For each specific computed row $(n,u)$ with $D > 1$, the value
  count$(r=0)$ is exact.  The zero rows identified are provably zero rows.
- The equidistribution formulas (rms $\approx 1/\sqrt{C}$, Poisson occupancy)
  hold for the tested rows, regardless of whether Collatz is true.

**Would follow from Collatz** (not proved):
- Every row $(n,u)$ with $D > 1$ is either a zero row or has only $x = 1$
  as its cycle solution (the trivial cycle at higher period).
- There is no row $(n,u)$ with $D > 1$ where count$(r=0) > 0$ and $x = \rho/D$
  is a new odd positive integer $> 1$.

### 9e. The statistics are scale-free: no trend in cycle likelihood with row size

The equidistribution result is stable across three orders of magnitude in $D$
(§8) with no measurable trend.  The rms ratio ≈ 0.96 is constant; the Poisson
error stays $\leq 0.25$ pp.  The probability that a given row is a zero row
under the null model is $e^{-C/D}$, which depends on the ratio $C/D$ for that
specific row — a quantity that fluctuates without systematic trend along the
near-critical line.

This means the equidistribution result is consistent with two opposite
scenarios and cannot discriminate between them:

1. All sufficiently large rows are zero rows (as the Collatz conjecture
   requires for $D > 1$).
2. Some large rows are open rows with new cycle solutions at large $x$.

The statistics carry no information about which scenario obtains.  Computational
verification has ruled out cycles with starting values below some large bound
(currently $x \lesssim 10^{20}$); beyond that bound the question is open, and
nothing in the spectral or distributional analysis narrows it further.

This is the sharpest form of the negative result from this probe series:
**the equidistribution of $\rho \bmod D$ is scale-invariant and discriminates
neither the existence nor the absence of cycles at scales beyond what has been
directly computed.**

---

## 10. The recursion as conditioning: arithmetic supply as the obstruction locus

### 10a. What the equidistribution implies about the recursion

The cascade DP is a recursive construction, but $\rho(b)$ has a closed form:

$$\rho(b) = \sum_{k=0}^{u-1} 3^{u-1-k} \cdot 2^{p_k}$$

The equidistribution result — that $\rho(b) \bmod D$ scatters uniformly across
all nonzero residues with no detectable pattern — means the recursive dynamics
add no modular structure beyond what is already present in this closed-form
sum.  The recursion is algebraically transparent: it is an efficient route to
the closed form, not an independent source of arithmetic constraints.

**Consequence:** if count$(r=0) = 0$ for a zero row, this cannot be attributed
to the recursion imposing some special modular property.  The obstruction must
be a consequence of the closed-form arithmetic of

$$\sum_{k=0}^{u-1} 3^{u-1-k} \cdot 2^{p_k} \not\equiv 0 \pmod{D}$$

for all admissible position choices $0 \le p_0 < \cdots < p_{u-1} \le n-1$.

### 10b. Two necessary ingredients — and what each contributes

The obstruction requires exactly two algebraic elements:

**1. The arithmetic identity $2^n \equiv 3^u \pmod{D}$** (a property of $D =
2^n - 3^u$ as a number).  This is the identity that makes the modular
arithmetic of the cascade special with respect to this specific $D$.  Without
it — with an arbitrary modulus — there is no reason the closed form should
avoid $r = 0$.

**2. The closed form $\rho(b) = \sum 3^{u-1-k} \cdot 2^{p_k}$** (the specific
structure of the cascade sum).  This defines which integers are being reduced
mod $D$.  The weights $3^{u-1-k}$ and the position values $2^{p_k}$ are fixed
by the cascade; they are not free parameters.

The cascade recursion that builds $\rho$ step by step contributes nothing
beyond providing the closed form.  In particular:

- The fixed-weight word constraint (exactly $u$ positions chosen from
  $\{0, \ldots, n-1\}$) defines the **index set** of words whose $\rho$
  values are considered.
- The ordering and recursive combination of positions define which closed-form
  sums appear.
- Neither the ordering nor the recursion introduces additional congruence
  constraints mod $D$ — the equidistribution confirms this.

### 10c. Supply mechanics: cascade as index conditioning, arithmetic as outcome

In integer-supply terms, the cascade defines a **supply map**:

$$b \;\longmapsto\; \rho(b) \bmod D$$

The cascade recursion fixes the index set (fixed-weight binary words) and the
form of the map ($\rho$ as a weighted position sum).  It does not constrain
which residue classes are supplied.  The equidistribution result — accurate to
$\leq 0.25$ pp across $D$ up to $3 \times 10^9$ — confirms that the supply map
distributes residues uniformly, as if the cascade structure were absent.

The **obstruction** (zero supply at $r = 0$ for zero rows) is therefore a
property of the arithmetic of the supply map's output, not of the index set or
the recursive construction of the map.  The cascade is conditioning on which
sums to evaluate; the integer arithmetic of $D$ and the closed form of $\rho$
determine which residues those sums can reach.

This reframes the problem:

> **The cascade provides a specific, structured index set of integers
> (the $C(n,u)$ values $\rho(b)$).  Whether those integers supply $r=0$
> is determined entirely by their arithmetic mod $D$, not by how the
> cascade generated them.**

### 10d. Implication for proof strategy

Any proof of the zero-row condition for $D > 1$ rows would work on:

$$\sum_{k=0}^{u-1} 3^{u-1-k} \cdot 2^{p_k} \not\equiv 0 \pmod{2^n - 3^u}$$

using the identity $2^n \equiv 3^u \pmod{D}$ and the arithmetic of the
weighted sum — without invoking the cascade recurrence at any point.  The
recursion is a computational artifact.  The proof target is a statement about
integer divisibility, not about cascade dynamics.

This is a meaningful narrowing: the right framework for the obstruction is the
arithmetic of sums of the form $\sum m^{u-1-k} \cdot 2^{p_k}$ modulo
$2^n - m^u$, which is a number-theoretic question about integer supply,
independent of the cascade's recursive definition.  The cascade enters only
by specifying which $(n, u)$ pairs and which position sets $\{p_k\}$ are
relevant.

**Caveat:** the zero-row condition has not been proved in general.  For each
computed row it is an exact unconditional fact.  The argument above establishes
where a proof must live — in the integer arithmetic — not that such a proof
exists.

---

## Summary Table

| Probe | Finding | Class |
|---|---|---|
| Gaussian/moment density | Gaussian predicts $1/D$; exact is 0 for zero rows | Negative |
| Subgroup coset structure | No coset symmetry in $\|\hat{\mu}\|$ | Negative |
| Orbit $\langle 2 \rangle$/$\langle 3 \rangle$ at each $k$ | No concentration at generator orbits | Negative |
| RMS $\times \sqrt{D}$ scaling | No discriminant between zero and open rows | Negative |
| Peak phase across rows | Random; no clustering by row class | Negative |
| AP singleton theorem | $\rho_{\text{AP}}(a) = 2^a \cdot D$ for $n = 2u$ | **Exact** |
| Residue equidistribution (17 exact rows) | rms $\approx 1/\sqrt{C}$; occupancy $\approx 1-e^{-C/D}$; chi² uniform | **Quantitative** |
| Extended equidist. to $D \approx 3 \times 10^9$ | Poisson error $\le 0.25$ pp; coll. ratio 0.92–0.99 at large $K$ | **Quantitative** |
| Scope and limits (§9) | $r=0$ not generically rare; scale-free; no cycle-likelihood trend with $n$ | **Negative** |
| Recursion as conditioning (§10) | Obstruction is arithmetic supply, not cascade dynamics; recursion algebraically transparent | **Structural** |

---

## Interpretation

The CF spectrum captures all divisibility information but concentrates it
in a way that resists every generic structural characterization tested.  The
obstruction ($P(D \mid \rho) = 0$) is an exact algebraic cancellation among
the $D-1$ non-trivial phase sums; it is not visible to moments, not explained
by group-theoretic coset structure, not concentrated at cascade-generator
frequencies, and not signalled by peak phase or second-moment scaling.

The one positive result — the AP singleton theorem — works because
arithmetic-progression words have a clean closed form for $\rho$, not because
of any hidden CF structure.  Its scope is limited to $n = 2u$ rows, which are
a measure-zero slice of the problem.

The extended equidistribution results (§§8–9) close off the statistical-structure
avenue definitively at current computational scales.  The cascade numerator
$\rho(b) \bmod D$ behaves as random noise relative to $D$; the recursion is
algebraically transparent and introduces no modular fingerprint.

The framing in §10 gives the sharpest structural conclusion of this probe
series: the cascade is conditioning on the supply index (which integers
$\rho(b)$ to evaluate), not on the residue outcome.  The obstruction at $r=0$
for zero rows is a property of integer arithmetic — whether $\sum 3^{u-1-k}
\cdot 2^{p_k}$ is divisible by $2^n - 3^u$ — and any proof must operate at
that level.  The cascade dynamics are irrelevant to the proof target; the
recursion need not appear.

The CF bridge remains a valid exact framework, but the path forward is integer
supply: characterising which residues $\sum m^{u-1-k} \cdot 2^{p_k}$ can
reach modulo $2^n - m^u$, using the identity $2^n \equiv m^u$ as the primary
algebraic lever.  The natural question is whether that identity, combined with
the structure of the position set $\{p_k\} \subseteq \{0,\ldots,n-1\}$, forces
a hard zero at $r=0$ for all $D > 1$ rows — a number-theoretic statement
independent of the Collatz recursion.
