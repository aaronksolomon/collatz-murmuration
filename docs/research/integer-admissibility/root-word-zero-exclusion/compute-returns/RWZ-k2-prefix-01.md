# RWZ K2 Prefix 01 Compute Return

Date: 2026-08-19

Status: stopped exact probe outcome; all depths through $Q=20$ completed;
supporting evidence, not an empirical or theoretical result

## Compute Statement

On

```math
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
```

the preregistered exact two-cap prefix relaxation began with $18{,}206$
top-contact tuples in $512$ projected
$(\operatorname{edge}_2,\operatorname{edge}_3)$ modes. It completed the
following residual-depth ladder:

| $Q$ | Input tuples | Survivors | Eliminated | Surviving edge modes | Maximum $\operatorname{edge}_3$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 18,206 | 18,195 | 11 | 511 | 23 |
| 4 | 18,195 | 18,195 | 0 | 511 | 23 |
| 6 | 18,195 | 18,194 | 1 | 511 | 23 |
| 7 | 18,194 | 18,183 | 11 | 510 | 23 |
| 8 | 18,183 | 18,183 | 0 | 510 | 23 |
| 12 | 18,183 | 17,995 | 188 | 507 | 23 |
| 16 | 17,995 | 17,799 | 196 | 505 | 22 |
| 20 | 17,799 | 17,530 | 269 | 499 | 21 |

At the completed $Q=20$ frontier, survivor counts by ternary edge are

```math
\begin{array}{c|rrrrrrrrrrrr}
r&0&1&2&3&4&5&6&7&8&9&10&11\\
N_r&2626&2266&1947&1782&1514&1376&1143&947&843&681&594&461\\
\hline
r&12&13&14&15&16&17&18&19&20&21\\
N_r&360&298&221&171&120&87&52&27&12&2.
\end{array}
```

The broad $Q=24$ pass was stopped by `SIGTERM` at a durable inner boundary.
It had recorded four provisional tuple eliminations, leaving $17{,}526$ rows
in the partial checkpoint. Because $Q=24$ did not complete, those four rows
are not used in the certified completed-depth counts. The adaptive successor
reconstructs the $17{,}530$-tuple $Q=20$ frontier and scans its highest
ternary-edge slices first.

## Exact Controls

The run reproduced the $512$ edge modes, $2{,}767$ first-contact cells, and
$18{,}206$ exact top tuples. Focused controls matched direct exhaustive
prefix enumeration, reconstructed accepted bitset paths, checked normalized
and direct collision coordinates, rejected the rigid $r=24$ branch modulo
$8$, and retained the registered early-second-cap $r=23$ witness modulo
$256$. The focused RWZ test set passed (`13 passed`) before launch; the full
repository suite was not run.

## Artifacts

- Operational manifest:
  [`RWZ-k2-prefix-01-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-k2-prefix-01-summary.md)
- Depth ledger and stopped tuple state:
  [`working_data/root-word-zero-exclusion/`](../../../../../working_data/root-word-zero-exclusion/)
- Preregistration:
  [`rwz-k2-prefix-01.md`](../preregistrations/rwz-k2-prefix-01.md)
- Adaptive successor:
  [`rwz-k2-boundary-01.md`](../preregistrations/rwz-k2-boundary-01.md)
- Implementation and focused tests:
  [`tools/probe_rwz_k2_prefix.py`](../../../../../tools/probe_rwz_k2_prefix.py),
  [`tests/test_probe_rwz_k2_prefix.py`](../../../../../tests/test_probe_rwz_k2_prefix.py)

Pinned stopped-artifact SHA-256 values are

```text
depths      c0778b7930f504fb09ea0ce337e359444c18f8e178772e42bea42060f82366be
tuples      f783873f21fab2ca589cdec791e723740825457941527d1e5c32676ef0d682ff
checkpoint  3c556c06073b5e3819a7486703e2a5869e1312de80df435e8df083cb96455256
```

## Scope Boundary

The completed rows concern only the exact preregistered two-cap prefix
relaxation. An eliminated tuple fails that necessary congruence at the stated
depth; a survivor is not a neutral filter, full-$D$ zero, legal cycle, or
Collatz cycle. No conclusion uses verification through $2^{75}$.
