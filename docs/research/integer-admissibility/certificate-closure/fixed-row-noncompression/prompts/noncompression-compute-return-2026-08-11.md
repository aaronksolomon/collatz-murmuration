# APS Compute Return — Fixed-Row Noncompression Verification

Date: 2026-08-11

## Compute Statement

Clean detached reruns were executed for the exact `SSR-E1` and `SZA-E1`
finite domains using the existing reviewed probe implementations and the
original SZA source tables.

For the `SSR-E1` domain

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D=2^{u+z}-3^u>1,
\qquad
u+z\le18,
```

the rerun completed $13$ rows and $5{,}840$ nonzero legal bridges, found no
terminal hit, and recorded QF1 overload counts

```math
(N_{\mathrm{class}},N_{\mathrm{full}},N_{\mathrm{residual}},N_{\mathrm{carry}})
=(0,0,0,5572).
```

It also reproduced $14{,}640$ intermediate levels, $13{,}496$ full-order
intermediate classes, $5{,}789$ rowwise endpoint classes, $51$ collision
pairs, maximum fiber size $2$, no same-height collision, carry-deficit sign
counts $(5572,101,167)$ for positive, zero, and negative, and maximum carry
deficit $50$.

Its principal bridge, row, QF0-witness, and QF1-worst CSVs are byte-identical
to the 2026-08-09 originals.

For the `SZA-E1` panel

```math
(n,u)\in\{(12,7),(13,8),(18,11),(21,13)\},
```

the rerun completed $17{,}690$ calibration and $4{,}617{,}596$ held-out
nonzero-frequency evaluations. The calibration selection remained
`no_calibration_threshold`. The calibration and held-out frontier, envelope,
and row CSVs and the calibration selection JSON are byte-identical to the
2026-08-09 originals.

At $(S,K)=(4,32)$, the rowwise unclassified $L^1$ mass ratios were

```math
(0.85382859418839596,
  0.93765948979653257,
  0.99616251081927598,
  0.99936569615536885),
```

and every rowwise envelope ratio was $1$. The maximum conjugacy and imported
spectrum discrepancies were respectively $4.5474735088646412\times10^{-13}$
and $1.3642420526593924\times10^{-12}$.

## Artifacts And Scope Boundary

- operational manifest:
  `working_data/fixed-row-noncompression/noncompression-verification-summary-2026-08-11.md`
- SSR prefix: `working_data/space-scale-rigidity/ssr_qf01_n18_audit_20260811`
- SZA prefixes:
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_calibration_audit_20260811`
  and
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_heldout_audit_20260811`
- focused tests: $3+4=7$ passed

This return verifies reproducibility on the exact declared finite domains. It
makes no asymptotic, cycle-exclusion, or universal analytic-impossibility
claim.
