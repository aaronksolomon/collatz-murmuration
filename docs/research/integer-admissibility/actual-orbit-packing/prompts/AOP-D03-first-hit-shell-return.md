# AOP Direction-03 Adaptive First-Hit Shell Compute Return

Date: 2026-08-13

Status: completed finite probe outcome; supporting evidence only

## Compute statement

For the frozen discovery/validation panel, the round generated every
coefficient-first-hit mechanical prefix and its preregistered adaptive delay
shells. Every emitted word obeyed

```math
j_t\le\lfloor t\lambda_3\rfloor\quad(0\le t<K),
\qquad
N=\lceil K\lambda_3\rceil<n,
\qquad
0<N-K\lambda_3<n-u\lambda_3.
```

It computed exact $\rho(w)$, $D_K$, $\operatorname{Lift}_K(w)$,
$\mathcal M_K$, mechanical defect, $\mathcal B_{K;n,u}$, and

```math
\operatorname{LiftRatio}_{\mathrm{FH}}
=
\frac{\operatorname{Lift}_K(w)}{\mathcal B_{K;n,u}}.
```

The strict $K<u$ filter survives only when
$\operatorname{LiftRatio}_{\mathrm{FH}}<1$. The $K=u$
terminal-even branch used the non-strict test and separately solved

```math
(2^{\ell_{\mathrm{even}}}-1)x_{\min}
\equiv\operatorname{Lift}_u(w)\pmod{D_u},
\qquad
D_u:=2^{\lceil u\lambda_3\rceil}-3^u.
```

No complementary-return completion was inferred.

## Adaptive domain and exact statistics

The panel contained $13$ coprime positive-determinant rows: $6$ discovery
and $7$ validation. Three closest record rows had no proper eligible $K$ and
routed exactly to full coefficient first return. The other $10$ rows supplied
$840$ eligible $K$ values.

The durable stream contains $34{,}813$ records:

| Shell or branch | Records |
|---|---:|
| Mechanical | $840$ |
| Exactly one delayed bit, delay $1$--$4$ | $33{,}671$ |
| Exactly two delayed bits, delays $1$--$2$ | $302$ |
| Exactly three unit-delayed bits | $0$ |
| Strict $K<u$ branch | $34{,}533$ |
| Terminal-even $K=u$ branch | $280$ |

Eight rows crossed the preregistered stage-2 trigger
$\operatorname{LiftRatio}_{\mathrm{FH}}\le3$. No row crossed the stage-3
trigger $\operatorname{LiftRatio}_{\mathrm{FH}}\le5/4$.

There were zero strict-branch lift-filter survivors in discovery or
validation and zero terminal-branch lift-filter survivors. All $280$
terminal congruences were soluble; on the four elevated rows
$\ell_{\mathrm{even}}=1$, so the terminal multiplier is
$2^{\ell_{\mathrm{even}}}-1=1$ and this congruence alone gives no exclusion.

The minimum strict ratio was

```math
\operatorname{LiftRatio}_{\min}
=
2.51370828772988689959430436180500495757486169350641\ldots
```

on the validation row $(n,u)=(231,145)$ at $K=5$, with one delayed bit:

```math
(j_0,\ldots,j_4)=(0,1,3,4,5),
\qquad
(d_0,\ldots,d_4)=(0,0,0,0,1),
\qquad
\operatorname{Lift}_5(w)=3.
```

The best mechanical ratio was
$5.428895774329841094409259884609\ldots$ on the same row at $K=1$.
The best two-delay ratio was
$8.379027625766289665314347872683\ldots$ on the same row at $K=5$;
the two-delay expansion did not improve the one-delay adversary.

## Verification and artifacts

An independent full-stream replay recomputed all positions, first-hit
inequalities, delays, numerators, denominators, lifts, exact rational bounds,
ratios, branch filters, and terminal congruence solubility:

```text
records=34813, strict=34533, terminal=280,
strict_survivors=0, terminal_survivors=0, failures=0
```

Focused verification passed (`6 passed`), and Ruff passed.

- Preregistration:
  `working_data/actual-orbit-packing/first-hit-shell-01/preregistration.md`
- Operational manifest:
  `working_data/actual-orbit-packing/first-hit-shell-01/probe_summary.md`
- Streaming records:
  `working_data/actual-orbit-packing/first-hit-shell-01/probe_records.csv`
- Checkpoint and log:
  `working_data/actual-orbit-packing/first-hit-shell-01/probe_checkpoint.json`,
  `working_data/actual-orbit-packing/first-hit-shell-01/probe.log`
- Pre-data domain-validation failure log:
  `working_data/actual-orbit-packing/first-hit-shell-01/failed-01.log`

This outcome is restricted to the frozen rows and adaptive shells. It does
not exclude arbitrary first-hit words, enforce a complementary positive
return, resolve the full-first-return rows, or establish a completed orbit.
