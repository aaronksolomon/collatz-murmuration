# RWZ R22 Certificate 02 Compute Return

Date: 2026-08-19

Status: completed exact probe outcome; independently audited finite
certificate

## Compute Statement

At

```math
\operatorname{edge}_3(F)=22,
```

exact top-contact regeneration gives $11$ geometric cells and $24$
multiplier cases. The established analytic screens dispose of $11$ cases.
For the remaining six cells, the exact early-cap-aware dyadic obligations
were

```math
\begin{array}{c|c|c|c}
(\ell,t_1,p_{t_1},a_1)&\mu&Q&N_{\mathrm{sched}}\\ \hline
(4,4,0,1)&1&12&49\\
(4,4,0,2)&1,3&12&38\\
(5,5,0,1)&1&12&56\\
(5,5,0,2)&1&12&45\\
(2,2,0,1)&3,5,7,9,11&16&66\\
(3,3,0,1)&1,3,5&20&117.
\end{array}
```

Both exact reachability engines agreed on every one of the $371$ schedules.
None of the $13$ registered residues

```math
-\mu3^{22+t_1+1}\pmod{2^Q}
```

belongs to its cell-level reachable union:

```math
N_{\mathrm{target}}=13,
\qquad
N_{\mathrm{retained}}=0,
\qquad
N_{\mathrm{witness}}=0.
```

The cell-level reachable-set cardinalities are

```math
(690,872,923,1096,2549,22444),
```

in the table order above.

## Artifacts

- Series manifest:
  [`RWZ-r22-cert-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-r22-cert-summary.md)
- Canonical operational manifest:
  [`RWZ-r22-cert-02-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-r22-cert-02-summary.md)
- Partition, cell, target, schedule, event, checkpoint, witness, and log
  artifacts:
  [`working_data/root-word-zero-exclusion/`](../../../../../working_data/root-word-zero-exclusion/)
- Preregistration:
  [`rwz-r22-cert-01.md`](../preregistrations/rwz-r22-cert-01.md)
- Implementation and focused tests:
  [`tools/probe_rwz_r22_cert.py`](../../../../../tools/probe_rwz_r22_cert.py),
  [`tests/test_probe_rwz_r22_cert.py`](../../../../../tests/test_probe_rwz_r22_cert.py)

Pinned canonical-artifact SHA-256 values are

```text
partition   0f7410f8d4d8aada74dea6759943cc9c69d6dcd2f3377d1fb40e661d7fe02d2f
cells       453e1e1c35e992bff070db9845e1eb60040966a000e47528ca516392a0d57f2b
targets     650f59df71926a0e61f6954930ebf1f1234d5a9aa3a259f988293256c0c28d5a
schedules   df35879e62e185d2e4a67344e3f4f97bad7648beca5ab525e0152faffcd0c44b
witnesses   e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
checkpoint  8ac7a6372084acc8a6b09a79fe6d5ac7778ff7a9eaa89300be201c0b44600e6d
events      42c2511656219f0cfe02406ea26cec490562d1200eac94849aa42e1ecde4003b
log         556dfd95fea4993f883c97a2c7a33e45a9bdd5c6d9d3299724c9aa8ee9283655
```

## Scope Boundary

This exact outcome covers only the six registered finite cells at
$\operatorname{edge}_3(F)=22$ after the eleven established analytic
dispositions. It imports no verified-basin, state-size, or
$x_{\min}<2^{75}$ bound. It does not test higher-generator filters, affine
identity words directly, or positive cycles.
