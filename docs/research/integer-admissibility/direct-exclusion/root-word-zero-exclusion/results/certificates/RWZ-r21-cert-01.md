# RWZ R21 Certificate 01 Compute Return

Date: 2026-08-19

Status: completed exact probe outcome; independently audited finite
certificate

## Compute Statement

The pinned residual-$Q=20$ boundary at

```math
\operatorname{edge}_3(F)=21
```

contains exactly the two top-contact cells

```math
(5,5,0,2),
\qquad
(7,7,0,4),
```

ordered as $(\ell,t_1,p_{t_1},a_1)$. The old boundary-$Q=24$ certificate
exhausted all $153$ schedules of the second cell and eliminated its sole
multiplier $\mu=1$. In the first cell, the complete multiplier range is
$\{1,3,5\}$; the established analytic screen excludes $\mu=5$ with exact
margin

```math
88{,}404{,}185{,}268{,}882>0.
```

Canonical run `RWZ-r21-cert-01` evaluated both remaining targets
$\mu\in\{1,3\}$ over all $173$ cap schedules at residual depth $Q=24$.
Both exact reachability engines agreed on every schedule. The target
decisions are

```math
\begin{array}{c|c|c|c}
\mu&-\mu3^{27}\bmod2^{24}&N_{\mathrm{match}}&\text{status}\\ \hline
1&16{,}285{,}765&0&\text{eliminated}\\
3&15{,}302{,}863&0&\text{eliminated}.
\end{array}
```

The union statistics are

```math
N_{\mathrm{sched}}=173,
\qquad
N_{\mathrm{dual}}=173,
\qquad
\#\operatorname{Reach}^{\mathrm{loc}}_{24}=569{,}219,
\qquad
N_{\mathrm{witness}}=0.
```

Its exact bitset SHA-256 is
`fb2c04d9ebb67c18af79fa79f69f7ef490707e600789345d37c6cc71776bd75d`.

## Artifacts

- Operational manifest:
  [`RWZ-r21-cert-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-r21-cert-summary.md)
- Canonical run manifest:
  [`RWZ-r21-cert-01-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-r21-cert-01-summary.md)
- Schedule, target, union, event, checkpoint, witness, and log artifacts:
  [`working_data/root-word-zero-exclusion/`](../../../../../working_data/root-word-zero-exclusion/)
- Preregistration:
  [`rwz-r21-cert-01.md`](../preregistrations/rwz-r21-cert-01.md)
- Implementation and focused tests:
  [`tools/probe_rwz_r21_cert.py`](../../../../../tools/probe_rwz_r21_cert.py),
  [`tests/test_probe_rwz_r21_cert.py`](../../../../../tests/test_probe_rwz_r21_cert.py)

Pinned canonical-artifact SHA-256 values are

```text
controls    c717e9361524cbf57b3625b35958c7aa2815811da17ee4c912086685a6b3119d
schedules   521c0e359165d996cf007cba652d04d6c3c2fcc7ce3596cde4cbe908849f3d66
targets     af123b1ae55b71e122e57abcc0fa669266a7c01bdeca773d93d3bd972c0abc97
union       23735dda270b7f58de127aceacde72f2724c812ff24f87ad3ba4aaf65f3afd28
witnesses   e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
checkpoint  15cb12b2b246d80fd89bc90a134aeac834cda065cbc441b8a79121d7aac51121
events      d4265ff2f4d49300415fe0c92cf67b1b1bbe894d10aa2c6bc064e32bb83e0fe3
log         95b7b542e46e7a63ff95f3b54d7d6ee26a9c57d939fe9c72968d9d824c0d9a2d
```

## Scope Boundary

This exact outcome covers only the two registered fixed-cell targets after
the pinned $Q=20$ boundary reduction and analytic $\mu=5$ disposition. It
imports no verified-basin, state-size, or $x_{\min}<2^{75}$ bound. The
reachable unions are local prefix relaxations, not legal-filter realization
sets. The outcome does not exclude the two-generator branch, higher-generator
filters, affine identity words directly, or positive cycles.
