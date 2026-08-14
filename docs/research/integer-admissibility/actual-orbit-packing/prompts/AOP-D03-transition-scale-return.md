# AOP Direction-03 Transition/Scale Compute Return

Date: 2026-08-13

Status: completed finite probe outcome; supporting evidence only

## Compute statement

The round implemented items 7.1--7.3 of the 2026-08-13 AOP theory return:

```math
X_{\mathrm{crit}}(t)
=
\max\{X\in\mathbb Z_{\ge1}:\mathfrak H_{a,b,t}(X)\ge\Lambda_{n,u}\},
\qquad
\Theta_t=\frac{\varepsilon_{n,u}X_{\mathrm{crit}}(t)}u,
```

and, at $(u,z,X)=(29,17,174)$, the finite optimization over all nonnegative
balanced connected transition matrices satisfying

```math
\sum_km_k=17,
\qquad
\sum_k km_k=29,
\qquad
\sum_pN_{pq}=\sum_qN_{pq}=m_p.
```

All selected assignments were checked by exact rational products. Failures
and global comparisons used directed $10^{-70}$ scaled-log upper
certificates. No assignment interval was unresolved.

## Exact statistics

The optimizer domain contained $3$ transition classes at $(17,10)$ and $5$
at $(29,17)$. The adjacent-cylinder input and matching functional collapsed
exactly by $t$.

| $(u,z)$ | $t$ | $X_{\mathrm{crit}}$ | $\Theta_t$ |
|---:|---:|---:|---:|
| $(17,10)$ | $1$ | $25$ | $0.08181983491227193424476169541$ |
| $(17,10)$ | $2$ | $43$ | $0.1407301160491077269009901161$ |
| $(17,10)$ | $3$ | $43$ | $0.1407301160491077269009901161$ |
| $(29,17)$ | $1$ | $121$ | $0.1505718954987227337527601961$ |
| $(29,17)$ | $2$ | $139$ | $0.1729710204489459503440798947$ |
| $(29,17)$ | $3$ | $139$ | $0.1729710204489459503440798947$ |
| $(29,17)$ | $4$ | $139$ | $0.1729710204489459503440798947$ |
| $(29,17)$ | $5$ | $139$ | $0.1729710204489459503440798947$ |

Each recorded $X_{\mathrm{crit}}$ had a nonnegative exact feasible margin,
and each $X_{\mathrm{crit}}+1$ had a negative directed upper margin.

The joint domain comprised $77$ multiplicity profiles and $5{,}802$
balanced connected transition matrices. At $X=174$, $2{,}534$ matrices had
an exact feasible matching survivor, $3{,}268$ were certified exclusions,
and $0$ were unresolved.

The unique certified maximizing matrix had

```math
(m_1,m_2,m_3,m_4)=(9,5,2,1),
```

equivalently run-tail profile $(17,8,3,1)$, with

```math
\begin{aligned}
&(N_{11},N_{12},N_{13},N_{21},N_{22},N_{31},N_{34},N_{42})\\
&\qquad=(4,3,2,4,1,1,1,1).
\end{aligned}
```

Its exact feasible log margin was
$0.006352812505473024364632831793$, and that feasible margin exceeded the
largest competing directed upper margin by
$0.000083493133220575118199853096$.

## Artifacts and scope boundary

- Operational manifest:
  `working_data/actual-orbit-packing/transition-scale-01/probe_summary.md`
- Streaming records:
  `working_data/actual-orbit-packing/transition-scale-01/probe_records.csv`
- Checkpoint and log:
  `working_data/actual-orbit-packing/transition-scale-01/probe_checkpoint.json`,
  `working_data/actual-orbit-packing/transition-scale-01/probe.log`
- Preserved stopped-launch artifacts:
  `working_data/actual-orbit-packing/transition-scale-01/partial-01-*`
- Focused verification: `4 passed`; Ruff passed.

This is an independent adjacent-cylinder matching calculation at two finite
rows and one declared joint scale. It applies no complementary-return filter,
does not enumerate first-hit shells, does not establish cycle completion, and
does not extrapolate the critical thresholds or joint optimizer beyond the
declared domains.

