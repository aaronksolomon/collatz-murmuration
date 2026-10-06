# AOP D2 Plateau--Cylinder Audit 01 — Factual Compute Return

Date: 2026-08-12

Status: completed finite null probe outcome; not an empirical or theoretical result

## Compute Statement

For preregistered sparse-excess ordered excursion skeletons derived from
two-level D1 profiles $B=(r,u-r)$, compute the canonical bridge
$L_{\mathcal S}$, Knight boundary support, plateau count
$K_{\mathcal S}$, zero-source gaps, and the exact finite `IA-R3.36` plateau
inequality. Independently compare direct affine-return divisibility with the
Knight-boundary admissibility test. Admit a skeleton to AOP cylinder and
capacity checks only if it is an exactly integral positive least-period
completion surviving the plateau gate.

## Exact Statistics

- Registered domains: $12$; four discovery and eight validation.
- Coprime positive-$D$ rows reached: $27$.
- Primitive ordered skeletons: $3{,}039$.
- Discovery/validation skeletons: $357/2{,}682$.
- Boundary-support/plateau-count mismatches: $0$.
- Direct-affine/Knight-boundary admissibility mismatches: $0$.
- Finite plateau passes/rejections: $2{,}996/43$.
- Validation plateau rejections: $10$; each was a height-zero mechanical
  bridge with $K_{\mathcal S}=1$.
- Nonzero validation bridges: $2{,}672$; plateau rejections: $0$.
- On nonzero validation bridges:
  $19\le K_{\mathcal S}\le372$ and
  $-282\le K_{\mathcal S}-r_{\mathrm{def}}\le8$.
- Integer-admissible skeletons: $0$.
- Positive least-period completions: $0$.
- Cylinder identity/capacity checks entered: $0$.

## Selected Finite Cases

The ten validation plateau rejections occurred at

```math
(u,r,z)\in
\{(101,92,92),(101,93,93),(193,184,184),
(375,367,367),(376,367,367)\},
```

with two spaced/offset-spaced deterministic orderings per row. Each produced
the height-zero mechanical bridge, $K_{\mathcal S}=1$, and a single cyclic
zero-source gap of length $u-1$.

## Artifacts And Scope Boundary

- Domain, seeds, generation law, falsification targets, and launch correction:
  `working_data/actual-orbit-packing/d2-audit-01/preregistration.md`.
- Streaming records:
  `working_data/actual-orbit-packing/d2-audit-01/aop_d2_audit01_restart_records.csv`.
- Operational manifest, checkpoint, and log share prefix
  `working_data/actual-orbit-packing/d2-audit-01/aop_d2_audit01_restart`.
- Reproducer: `tools/probe_aop_d2_plateau_cylinder.py`.
- The ordered-skeleton domain is sampled, not exhaustive. Formal plateau
  survivors are not actual orbits. No integer completion entered the cylinder
  stage, so the audit does not test a hybrid plateau--cylinder incompatibility,
  establish `AOP-R14.2` or `AOP-R14.3` failure, compare
  $K_{\mathcal S}$ with $r_{\mathrm{def}}$, or prove a D2 deficit.
