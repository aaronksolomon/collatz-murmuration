# SZA Staged Residual-Tower Census — Preregistration

Date: 2026-08-08

Status: preregistered third computation round; no tower census inspected at
registration

Governing direction:
[`sparse-zero-avoidance-directions.md`](./sparse-zero-avoidance-directions.md)

## 1. Scope And Purpose

This is the first, deliberately staged implementation of Spike D. It measures
the exact legal, real first-hit, dyadic suffix, and terminal gates already
proved in `APS-R17`, `APS-R17a`, and `SZA-R4`--`SZA-R5`. It does not yet invent
a ternary or proper-window gate. Those interfaces will be implemented only if
the proved gate stack emits a sufficiently small or recurrent survivor
language to classify.

The exhaustive cycle-facing rows are

```math
(n,u,z)\in\{(8,5,3),(13,8,5),(18,11,7),(21,13,8)\}.
```

Rows $(8,5,3)$ and $(13,8,5)$ are calibration rows. Rows $(18,11,7)$ and
$(21,13,8)$ are held out until all exact tower identities pass on the
calibration rows.

## 2. Canonical Tower

For every positive-height $L\in\mathcal L_{u,z}$, compute exactly the
`APS-R17` objects

```math
L^{[h]},\quad \mathbf e^{[h]},\quad \mathbf v^{[h]},\quad
\mathbf m^{[h]},\quad \mathbf q^{[h]},\quad
\boldsymbol\xi^{[h]},\quad \mathbf s^{[h]}
\qquad(0\le h\le H).
```

All rounding uses exact rational arithmetic. Every centered coordinate must
lie strictly in $(-1/2,1/2)$ and every `APS-R17.4` recurrence must hold
coordinatewise.

The real first-hit gate is

```math
\mathcal G_{\mathrm{real}}
:=\left\{L:
\mathbf q^{[h]}\ne0,
\quad
\|\boldsymbol\xi^{[h]}\|_\infty\ge\frac9{59}
\quad(1\le h<H)
\right\}.
```

This is a necessary condition for a height-minimal terminal hit on the strict
cycle-facing strip. The centered-cell condition itself is also checked but is
canonical and is not counted as independent survivor loss.

## 3. Dyadic Suffix Gates

For $1\le k\le H$, form the exact `SZA-R5` quantities

```math
\mathbf S_k^{\mathrm{tow}}
=\sum_{j=0}^{k-1}2^j\mathbf s^{[H-j]},
\qquad
\mathbf E_k^{\mathrm{tow}}
=\sum_{j=0}^{k-1}2^j\mathbf e^{[H-j]}.
```

The depth-$k$ suffix survivor gate is

```math
\mathcal G_{2,k}
:=\left\{L\in\mathcal G_{\mathrm{real}}:
\mathsf A\mathbf S_k^{\mathrm{tow}}
\equiv\mathbf E_k^{\mathrm{tow}}\pmod{2^k}
\right\}.
```

By the unrestricted telescoping identity,

```math
\mathsf A\mathbf S_k^{\mathrm{tow}}
-\mathbf E_k^{\mathrm{tow}}
=2^k\mathbf q^{[H-k]}-\mathbf q^{[H]},
```

so this gate is independently checked against
$\mathbf q^{[H]}\in(2^k\mathbb Z)^u$. A true terminal hit survives every
available depth.

For each parent-depth vector, also compute the unique `SZA-R5.5` code

```math
\mathbf C_k
:=\mathsf A^{-1}\mathbf E_k^{\mathrm{tow}}\pmod{2^k}.
```

## 4. Terminal Gate And Recorded Statistics

The terminal gate is

```math
\mathcal G_{\mathrm{term}}
:=\{L\in\mathcal G_{\mathrm{real}}:\mathbf q^{[H]}=0\}.
```

It must agree exactly with the rooted-loss target congruence used by the
spectral probe.

At every row and depth, stream:

1. eligible bridges with $H\ge k$;
2. real-first-hit survivors;
3. dyadic survivors $|\mathcal G_{2,k}|$ and their transition ratio;
4. distinct suffix codes, code merges, and distinct code transitions;
5. height and terminal-residual-rank distributions; and
6. complete signatures for the sixteen bridges with greatest dyadic survival
   fraction, ordered by decreasing $k_{\max}/H$, decreasing $k_{\max}$,
   increasing terminal residual rank, then lexicographically by $L$.

Here $k_{\max}$ is the largest consecutive suffix depth survived. Terminal
hits are ranked with $k_{\max}=H$ but are separately identified.

## 5. Decision Rule

This stage is informative only if the suffix gates produce one of three
distinguishable outcomes:

1. **rapid loss:** survivor ratios are uniformly small after bounded depth;
2. **renormalized plateau:** long survivors collapse into few repeated codes
   or transitions; or
3. **persistent entropy:** many distinct codes survive to a positive fraction
   of bridge height.

Rapid loss supports seeking a quantitative dyadic/real transversality bound.
A renormalized plateau supports adding Christoffel or ternary classification
to the emitted signatures. Persistent entropy means the dyadic/real stack is
insufficient and the next primary implementation must be an independent exact
ternary/proper-window gate.

Finite terminal emptiness is calibration only. If almost every terminal
residual already fails at $k=1$, the probe has exposed a shallow parity filter,
not multiscale transversality; it must not be presented as evidence for an
asymptotic first-hit theorem.

## 6. Held-Out Parity Addendum

Date frozen: 2026-08-08, after the two calibration rows and before either
held-out tower row was inspected.

All 104 positive calibration towers fail $\mathcal G_{2,1}$. This is not a
mere consequence of a residual alphabet omitting nonzero even values: the
observed terminal coordinates span the full alphabet
$\{-3,-2,-1,0,1,2,3\}$, including 200 occurrences of $\pm2$.

The frozen held-out prediction is

```math
|\mathcal G_{2,1}|=0
```

on each of $(18,11,7)$ and $(21,13,8)$. If it passes, the staged tower census
has found no multiscale survivor language. The next analytic spike is instead
the exact parity-rigidity proposition

```math
\mathbf q^{[H]}\in(2\mathbb Z)^u
\stackrel{?}{\Longrightarrow}
\mathbf q^{[H]}=0
```

on the legal cycle-facing parent-depth population. This proposition is not
currently proved. If the held-out prediction fails, retain the surviving
codes and resume the deeper dyadic/real classification specified above.

## 7. Exceptional-Signature Extension

Date frozen: 2026-08-08, after rows through $(21,13,8)$ and before row
$(23,14,9)$ was inspected.

The parity prediction failed on exactly three bridges: two of 1,767 positive
towers on $(18,11,7)$ and one of 9,689 on $(21,13,8)$. All three fail at depth
two. Their terminal residuals have the common exact signature

```math
\mathbf q^{[H]}=2\boldsymbol\delta,
\qquad
\delta_t\in\{-1,0,1\},
\qquad
|\operatorname{supp}\boldsymbol\delta|=6,
```

with signs alternating in cyclic support order.

The extension row is the next strict cycle-facing coprime row
$(n,u,z)=(23,14,9)$, containing exactly 35,530 legal bridges. The frozen
predictions are:

1. $|\mathcal G_{2,2}|=0$; and
2. every $\mathcal G_{2,1}$ survivor has the displayed rank-six primitive
   alternating-seam signature.

Failure of the first prediction restores genuine deeper tower survivors and
requires continued multiscale classification. Failure of only the second
shows that the three observed objects do not define a stable exceptional
language. Passing both promotes the next probe from generic tower entropy to
exact classification of the parity-seam interface, followed by an independent
ternary/window test on that classified family.
