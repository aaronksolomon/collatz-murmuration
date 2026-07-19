# Central Bridge Empirical Results

Date: 2026-07-19

Status: canonical direction-shaping empirical-results surface

Only empirical findings durable enough to shape the IA program belong here.
Each promoted finding must state its exact finite or sampled domain, method,
integer-arithmetic model, raw artifact paths, reproducibility command, and
claim boundary.  Routine runs, evolving envelopes, and exploratory plots stay
in the active work ledger and the consolidated summaries under
`working_data/central_bridge_falsification/`.

## Finding Register

- [CBF-E1 — Exact adversarial deficit panels through $n=300$](#cbf-e1--exact-adversarial-deficit-panels-through-n300)

## CBF-E1 — Exact Adversarial Deficit Panels Through $n=300$

**Status: Exact sampled empirical finding.**

Three exact-integer panels tested the RBN-R7 boundary divisor condition using

```math
G_D(Q)=\gcd\!\left(D,\operatorname{cont}[QW_2]_{X^u=2}\right),
\qquad
\mathfrak d_D(Q)=D/G_D(Q).
```

The exhaustive calibration contains every maximum-root nonzero legal bridge
in the coprime positive-$D$ IA strip through $n=22$: 72,168 records on 19
rows.  The sampled panels use seed `20260719`, deterministic singletons, and
seeded interval, sparse, tall, dense, and quantized-jump generators.  The
seven-anchor panel requested 500 stochastic bridges per class at
$n=40,60,80,120,160,220,300$ and retained 16,022 unique bridges.  The broad
grid requested 100 per class on the closest positive-$D$ coprime row at every
$40\le n\le300$ and retained 142,770 unique bridges.

Across all three panels, the independently computed Knight-evaluation and
repayment-content gcds agreed on every record.  No record had
$\mathfrak d_D=1$, and no record passed the separate full bridge
integer-admissibility test.  The broad grid had 7,492 nontrivial gcd records
(`5.2476%`) distributed across 168 of 261 rows and all six retained
morphologies.  Its best normalized record had

```math
(n,u,K,M)=(55,34,19,3),
\qquad
G_D=99{,}391,
\qquad
\frac{\log_2\mathfrak d_D}{\log_2D}=0.6931642521\ldots.
```

The anchor panel's 57 nontrivial gcd records occurred only at $n=40,80,300$;
the other four anchor rows had gcd one throughout.  Thus sparse cross-scale
anchor comparisons are confounded by row-specific denominator arithmetic.
The grid is the appropriate current sampled baseline for comparing bridge
morphologies.

**Arithmetic model.**  Bridge legality, boundary coefficients, cyclic
repayment product, contents, modular Knight evaluation, gcds, deficits, and
the separate full bridge congruence are computed with exact Python integers.
Only displayed logarithms and normalized ratios are floating renderings.

**Artifacts and reproduction.**  The consolidated factual report, exact
domains, raw CSVs, metadata, logs, scripts, and commands are linked from
[`admissibility_deficit_multi_run_summary.md`](../../../../working_data/central_bridge_falsification/admissibility_deficit_multi_run_summary.md).
The governing probe is `tools/probe_adversarial_admissibility_deficit.py`.

**Boundary.**  The exhaustive claim stops at $n=22$.  Every larger panel is a
deterministic seeded sample from the stated generators on the stated rows.
Zero hits do not prove nonexistence, the normalized ratio is not asserted to
have asymptotic meaning, and observed morphology counts do not define a
probability law.
