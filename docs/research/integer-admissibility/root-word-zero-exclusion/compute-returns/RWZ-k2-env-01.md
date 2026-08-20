# RWZ K2 Envelope 01 Compute Return

Date: 2026-08-19

Status: completed exact probe outcome; supporting evidence, not an empirical
or theoretical result

## Compute Statement

On

```math
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
```

the preregistered $k=2$ necessary-inequality envelope scanned every
$0\le h\le35$ and every

```math
2\le e_2\le41,
\qquad
0\le e_3\le24.
```

The certified future-height stop used

```math
Q_h\le6{,}365{,}666{,}463
```

for all unscanned $h$. The strict multiplier ceiling was

```math
m\le556{,}387{,}125{,}038.
```

Of $1{,}000$ edge pairs, $512$ admit the exact multiplier divisor and
top-contact constraints. They contain $2{,}767$ feasible first-phase cells
and $18{,}206$ exact tuples $(e_2,e_3,t_1,p_1,a_1)$. All $512$ aggregated
edge modes survive the complete scalar relaxation, with joint floors

```math
\boxed{
a_2\ge3{,}723{,}676{,}124,
\qquad
t_2\ge89{,}119{,}913{,}735.}
```

Every evaluated child-root ceiling isolated the same value $c=75$ in
$x'_0<2^c$.

## Selected Boundary Cell

The $e_3=24$ slice contains one feasible edge mode and one exact top-contact
tuple:

```math
(e_2,e_3,t_1,p_1,a_1,m)
=(2,24,2,0,1,3^{24}).
```

Its optimized scalar values are

```math
h=34,
\qquad
Q_h=6{,}365{,}666{,}461,
\qquad
a_{2,\min}=3{,}723{,}676{,}124,
\qquad
t_{2,\min}=89{,}119{,}913{,}735.
```

## Artifacts

- Operational manifest:
  [`RWZ-k2-env-01-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-k2-env-01-summary.md)
- Heights, edge modes, exact top tuples, and survivors:
  [`working_data/root-word-zero-exclusion/`](../../../../../working_data/root-word-zero-exclusion/)
- Preregistration:
  [`rwz-k2-envelope-01.md`](../preregistrations/rwz-k2-envelope-01.md)
- Implementation and focused tests:
  [`tools/probe_rwz_k2_envelope.py`](../../../../../tools/probe_rwz_k2_envelope.py),
  [`tests/test_probe_rwz_k2_envelope.py`](../../../../../tests/test_probe_rwz_k2_envelope.py)

The detached command completed with checkpoint status `complete`. The two
focused RWZ test files passed together (`7 passed`), and targeted Ruff checks
and format verification passed.

## Scope Boundary

The $512$ survivors satisfy only the preregistered scalar necessary system.
They are not legal ideals, neutral filters, full-$D$ zeros, or cycles. The
$18{,}206$ top tuples are exact only for multiplier feasibility and the
stated top-contact equations. No conclusion is made beyond the displayed
row or beyond those constraints.
