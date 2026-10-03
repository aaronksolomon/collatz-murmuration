# Density-to-root transfer with bounded weight contrast

Date: 2026-10-03. Status: proved uniform corollary and conditional sharpening.
This file follows the [results standard](../../../../results-file-standard.md).
No computation is used.

## Common Result Context

Use TRA-S130–S133's positive coprime legal-profile context, with
$D=2^n-3^u>1$, $n=u+z$, $0<z<u$, $U_t=\lfloor tz/u\rfloor$,
$L_0=L_u=0$, $L_{t+1}\le L_t+U_{t+1}-U_t$ and integer $L_t\ge0$.
Put $\Lambda=2^n/3^u$, $x=\rho(L)/D$ and $M=\rho(0)/D$.
The exact canonical-root probability and tail are

```math
v_t=2^{t+U_t}3^{u-1-t},\qquad
\pi_t=v_t/\sum_j v_j,\qquad
x/M=\sum_t\pi_t2^{-L_t},\qquad
T_H=\{t:L_t\ge H\},\quad d_H=|T_H|/u\quad(H\ge1).
\tag{TRA-DM.C1}
```

No integral-root hypothesis is needed for this identity. Let $S_+(I(L))$
be the total positive cell mass of the legal parent ideal, with the existing
RR numerator dictionary $4S_+(I(L))=\rho(0)-\rho(L)$. Then

```math
\frac{M-x}{M}=\frac{4S_+(I(L))}{DM},\qquad
S_+(I(L))=\frac14\sum_{H\ge1}2^{-H}\sum_{t\in T_H}v_t.
\tag{TRA-DM.C2}
```

This is the exact link between total parent mass and root headroom. It does
not give the mass of a specified removable filter or force any target hit.

## TRA-S134 — contrast-controlled mass of a phase set

**Status: Proved (elementary).**

**Bound Result.**
For any $N\ge1$ positive weights with $\max v/\min v\le\kappa$,
$\kappa\ge1$, a subset of density $d$ has normalized mass at least

```math
\mu(T)\ge\frac{d}{d+\kappa(1-d)}.
\tag{TRA-S134.A.1}
```

**Proof.** If $0<d<1$, put $m=\min v$; the selected mass is at least
$Ndm$, the unselected mass at most $N(1-d)\kappa m$.
Their ratio gives TRA-S134.A.1. The empty and full sets give the endpoints.
The bound is sharp over the class of weights with this contrast, attained
by selected weights $m$ and unselected weights $\kappa m$.
This does not assert that mechanical weights attain that extremum. $\square$

### TRA-S134, legal-profile consequence — all-height root and headroom bounds

**Status: Proved.**

**Bound Result.**
For the actual mechanical weights, $\max v_t/\min v_t<2\Lambda$.
Consequently

```math
\frac{M-x}{M}\ge
(1-2^{-H})\frac{d_H}{d_H+2\Lambda(1-d_H)},
\tag{TRA-S134.B.1}
```

and, more generally,

```math
\frac{M-x}{M}
=\sum_{H\ge1}2^{-H}\pi(T_H)
\ge\sum_{H\ge1}2^{-H}
\frac{d_H}{d_H+2\Lambda(1-d_H)}.
\tag{TRA-S134.B.2}
```

These hold for legal rational profiles as well as zeros.

**Proof.** $v_t/3^{u-1}=\Lambda^{t/u}2^{-\{tz/u\}}$ belongs to
$(1/2,\Lambda)$, proving the contrast bound. Apply TRA-S134.A to $T_H$ and
$x/M\le1-(1-2^{-H})\pi(T_H)$. The nonnegative identity
$1-2^{-L} =\sum_{H=1}^{L}2^{-H}$ gives the all-height formula.
There is no double counting: a height-$L$ phase contributes exactly
$1-2^{-L}$ across the nested tails. $\square$

### TRA-S134, joint-horizon consequence — stronger joint-horizon headroom consequence

**Status: Proved conditional on TRA-S132's hypotheses.**

**Bound Result.**
Use that theorem's fixed parameters $c>c_\theta$ and entropy condition,
with $u\to\infty$, $\Lambda\to1$ and $H=\lfloor\gamma\log_2u\rfloor+1$.
Since $\liminf d_H\ge c/(c+c_\theta)$,

```math
\liminf\frac{M-x}{M}\ge\frac{c}{c+2c_\theta}.
\tag{TRA-S134.C.1}
```

For zeros $\theta=0$, this improves TRA-S133's previous lower bound
$(c-c_0)/(c+c_0)$, because their difference is

```math
\frac{c}{c+2c_0}-\frac{c-c_0}{c+c_0}
=\frac{2c_0^2}{(c+2c_0)(c+c_0)}>0.
\tag{TRA-S134.C.2}
```

The finite transfer works even when a different valid density theorem
supplies only $0<d_H\le1/2$; strict majority is unnecessary for positive
fractional headroom. TRA-S134.C itself retains TRA-S132's full firing hypotheses.
For zeros, the root-count and selected-width consequences of TRA-S133 use the
larger headroom constant, with no new attainment conclusion.

## Prior boundary

WFE-W8/W9 already give the exact root measure, layer decomposition and
stronger finite-row localization using the sum of largest atoms.
TRA-S134.A–TRA-S134.C are a uniform contrast-based corollary and a sharpened bound for
TRA-S133; they do not supersede exact sorted-weight bounds or introduce a
second obstruction. The conceptual collapse is depth density -> weighted
mass -> root headroom, with one faithful measure at every height.


## Source map

[TRA-S130–S133](TRA-joint-horizon-results.md),
[WFE-W8/W9](../../../direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md),
and [RR common dictionary](../../../descent-completion/relative-response/results/relative-response-results.md).
Developed in [LOP8/10](../../../coordination/rounds/cr10/2026-10-03-cr10-LOP8-10-work.md);
independently reviewed in [JBR1/02](../../../coordination/rounds/cr10/2026-10-03-cr10-JBR1-02-rev.md).
