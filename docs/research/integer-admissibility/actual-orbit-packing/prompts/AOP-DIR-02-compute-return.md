# AOP Direction-02 Matching Fast-Fail Round — Factual Compute Return

Date: 2026-08-12

Status: completed finite probe outcome; not an empirical or theoretical result

## Compute Statement

For each registered primitive cyclic ordered excursion skeleton at
$x_{\min}\ge6u$, construct the exact `AOP-R13` adjacent cylinders and compare
the `AOP-R16` demand

```math
\Lambda_{n,u}=\frac{2^n}{3^u}
```

with:

1. the collision-free product $U$, obtained by assigning each state its least
   registered cylinder member without enforcing distinctness; and
2. an explicit injective greedy assignment product $G$.

All product comparisons are exact rational comparisons. Classify
$U<\Lambda_{n,u}$ as an upper exclusion,
$G\ge\Lambda_{n,u}$ as a feasible matching survivor, and
$G<\Lambda_{n,u}\le U$ as ambiguous. Solve only a frozen ambiguous band when
required by the preregistered stop rule.

## Exact And Sampled Statistics

### Small exact all-rank row

At $(u,z,x_{\min})=(5,3,30)$, all $7$ primitive cyclic skeletons across all
feasible ranks were upper-excluded. Survivors/ambiguous: $0/0$.

### Exact rank-10 composition class

At
$(u,z,x_{\min},r_{\mathrm{def}})=(17,10,102,10)$:

- exhaustive primitive skeletons: $1{,}144$;
- upper exclusions/greedy survivors/ambiguous: $1{,}039/0/105$;
- frozen ambiguous cases solved exactly: $105$;
- exact exclusions/survivors: $105/0$;
- exact search nodes: $434{,}066$;
- largest candidate-collision component: $6$ states;
- exact-margin range:
  $[-1.2615532704\times10^{-2},\;-9.1776238420\times10^{-3}]$.

### Larger adversarial rank-17 panel

At
$(u,z,x_{\min},r_{\mathrm{def}})=(29,17,174,17)$, the frozen panel contained
five deterministic adversarial designs and $2{,}048$ distinct seed-$33001$
random controls:

- primitive skeletons: $2{,}053$;
- upper exclusions/greedy survivors/ambiguous: $1/1{,}650/402$;
- random-control survivors: $1{,}650/2{,}048$;
- deterministic survivors/ambiguous/upper exclusions: $0/4/1$;
- survivor greedy-margin range:
  $[3.4651668251\times10^{-6},\;6.3528125055\times10^{-3}]$.

The separate witness audit reconstructed all $1{,}650$ declared survivors.
Every assignment used distinct integers, every integer belonged to the
corresponding state's first $r_{\mathrm{def}}$ cylinder candidates, and every
exact assignment product met $\Lambda_{46,29}$. Verification failures: $0$.

## Selected Finite Cases

The greatest recorded greedy margin was
$6.3528125055\times10^{-3}$ at

```math
K^{\mathrm{odd}}
=(1,1,1,2,1,1,3,1,3,4,2,1,1,2,1,2,2),
```

```math
K^{\mathrm{even}}=(1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1).
```

The sole Audit-04 upper exclusion was the deterministic two-lump odd-run
profile

```math
(1,1,1,1,1,1,1,1,7,1,1,1,1,1,1,1,7).
```

## Artifacts And Scope Boundary

- Reproducers:
  `tools/probe_aop_matching_fast_fail.py`,
  `tools/probe_aop_matching_exact.py`, and
  `tools/audit_aop_matching_survivors.py`.
- Focused regression:
  `tests/test_probe_aop_matching_fast_fail.py` ($6$ tests passed).
- Multi-run manifest:
  `working_data/actual-orbit-packing/matching-lift-multi-run-summary.md`.
- Raw streams, preregistrations, logs, and checkpoints:
  `working_data/actual-orbit-packing/matching-lift-01/` through
  `working_data/actual-orbit-packing/matching-lift-05/`.
- Independent full-record verification and corrected optimizer census:
  `working_data/actual-orbit-packing/dir02-verify-01/verify_summary.md`.

The $(5,3)$ and $(17,10)$ domains are exhaustive only as stated. The
$(29,17)$ domain is a fixed sampled panel outside five deterministic designs.
The positive compositions used in the latter two domains were not restricted
to the `AOP-R15` optimizer profile. Of the source rows, exactly $12$ at
$(17,10)$ and $2$ at $(29,17)$ had the optimizer profile; none was a matching
survivor. A corrected exhaustive optimizer census independently excluded all
$12$ primitive optimizer skeletons at $(17,10)$ and all $364$ at $(29,17)$.
The maximum-margin survivor instead had run-tail profile $(17,8,3,1)$.
All three scales use $x_{\min}=6u<2^{71}$ and therefore do not instantiate the
verified-basin cycle scale. A feasible cylinder matching is necessary but not
sufficient for positive integral completion. No first-hit lift was computed.
