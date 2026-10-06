# SZA Target-Budget Decomposition — Preregistration

Date: 2026-08-08

Status: preregistered adaptive second computation round; no target-budget
output inspected at registration

Governing direction:
[`sparse-zero-avoidance-directions.md`](./sparse-zero-avoidance-directions.md)

Input round:
[`sza-spectral-supply-preregistration.md`](./sza-spectral-supply-preregistration.md)

## 1. Decision Target

The first round showed on two pilot and two held-out rows that the largest
legal Fourier coefficients occur at unusually low occurrence-weighted toggle
phase energy. This round asks whether that classifier isolates a small enough
frequency family to support a target-specific major/minor decomposition.

No new bridge enumeration or target search occurs. The inputs are the frozen
full-spectrum CSVs from the first round.

## 2. Target-Phased Budget

For each row, retain

```math
A_k:=\frac1D e^{-2\pi i k r_*/D}Z_\chi(k),
\qquad 0\le k<D.
```

Then

```math
N_\chi(r_*)=\sum_{k=0}^{D-1}A_k,
\qquad A_0=\frac{|\mathcal L_{u,z}|}{D}.
```

For a frequency set $S\subseteq\{1,\ldots,D-1\}$, record

```math
\delta(S)=\frac{|S|}{D-1},
\quad
B_1(S)=\frac{\sum_{k\in S}|Z_\chi(k)|}
{\sum_{k=1}^{D-1}|Z_\chi(k)|},
\quad
B_2(S)=\frac{\sum_{k\in S}|Z_\chi(k)|^2}
{\sum_{k=1}^{D-1}|Z_\chi(k)|^2},
```

and the signed target contribution

```math
T(S)=\sum_{k\in S}A_k.
```

Also record the complement triangle budget

```math
U(S^c)=\sum_{k\notin S}|A_k|.
```

The trivial triangle-bound interface can only become closure-relevant if a
structurally describable $S$ has both small density and a complement budget
that can eventually be driven below the remaining exact margin.

## 3. Frozen Energy Families

The primary families are cumulative row-relative energy quantiles

```math
S_q:=\{k:E(k)\le q_q(E)\},
```

for

```math
q\in\{0.001,0.005,0.01,0.02,0.05,0.10,0.25,0.50\}.
```

Empirical-quantile ties are included. These sets are defined without using
$|Z_\chi(k)|$ or the target phase.

For scale calibration, also report the cumulative fixed thresholds

```math
E(k)\le e,
\qquad
e\in\{0.02,0.03,0.04,0.045,0.05,0.06\}.
```

The threshold $0.045$ was selected after the first-round observation that it
exceeds every top-sixteen energy on the four input rows; it is explicitly
post-pilot calibration, not a held-out prediction.

## 4. Concentration Inverse Statistics

Sort all nontrivial frequencies by increasing $(E(k),k)$. For

```math
\alpha\in\{0.50,0.90,0.99\},
```

record the least prefix density needed to capture at least an $\alpha$ share
of total nontrivial spectral $L^1$ mass and spectral $L^2$ mass. Record the
terminal energy and maximum coefficient omitted by each prefix.

These are diagnostics, not legal major arcs, because the prefix size is
defined using the desired captured mass after the energy ordering has been
fixed.

## 5. Falsification And Adaptation Rule

The elementary low-energy major/minor route is weakened if either:

1. capturing ninety percent of spectral $L^2$ mass requires a frequency
   density that does not decrease from the pilot rows to the held-out rows; or
2. the fixed threshold $E\le0.045$ has nondecreasing density and captures no
   stable share of spectral mass.

It receives provisional support if the fixed-threshold density falls while
its $L^2$ capture remains stable or rises, and if the quantile tables show a
concentration curve improving with scale.

Regardless of that verdict, report $T(S)$ and $U(S^c)$ without interpreting
finite cancellation as a proof. If low-energy sets organize spectral mass but
leave an enormous absolute complement budget, the next Fourier spike is an
inverse-description problem, not a direct triangle-bound attempt. If they do
not organize full spectral mass, move primary emphasis to the residual-tower
survivor probe while retaining toggle resonance only as a local diagnostic.
