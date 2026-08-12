# AOP D1 Run-Tail Round 01 — Factual Compute Return

Date: 2026-08-11

Status: completed finite probe outcome; not an empirical or theoretical result

## Compute Statement

For each preregistered $(x_{\min},u,r)$, every nonincreasing positive integer
profile

```math
B_1=r,
\qquad
B_1\ge B_2\ge\cdots>0,
\qquad
\sum_j B_j=u
```

was enumerated and the `AOP-R9.1` profile term was compared by exact rational
products after clearing its powers-of-three weights. The preregistered
front-loaded unique-maximizer statement and strict one-box front-loading
exchange statement were the falsification targets.

## Exact Statistics

- Triples: $24$ total; $12$ discovery and $12$ disjoint validation.
- Profiles: $309$ total, exhaustively enumerated within those triples.
- Unique front-loaded maximizer: $15/24$ triples.
- Front-loaded prediction counterexamples: $9/24$ triples, comprising $5/12$
  discovery and $4/12$ validation triples.
- Wrong-sign or zero-sign implemented front-loading exchanges: $9$; all nine
  were strict wrong-sign comparisons.
- Maximum ties: $0$.
- Exact $999/1000$-band nonmaximal profiles: $72$.
- Tested $x_{\min}>2^{71}$ triples: $6$; front-loaded unique maximizer on all
  $6$, with $72$ near-extremizers in total.

## Selected Cases

The smallest registered counterprofile is

```math
(x_{\min},u,r)=(5,8,3),
\qquad
B=(3,3,1,1),
\qquad
B^{\mathrm{front}}=(3,3,2).
```

After cancelling common factors and clearing weights, the exact comparison is

```math
\frac{17^3}{29^3}\frac{29}{5}
=\frac{4913}{4205}>1.
```

The smallest validation counterprofile is

```math
(x_{\min},u,r)=(7,11,4),
\qquad
B=(4,4,2,1),
\qquad
B^{\mathrm{front}}=(4,4,3).
```

The tested actual-scale cases had $r\in\{92,93,184\}$ and
$u-r\in\{6,7\}$; each maximizer was $(r,u-r)$.

## Artifacts And Scope Boundary

- Preregistration and exact domain:
  `working_data/actual-orbit-packing/run-tail-01/preregistration.md` and
  `working_data/actual-orbit-packing/run-tail-01/domain.csv`.
- Stream records, per-triple summaries, checkpoint, log, and operational
  manifest share prefix
  `working_data/actual-orbit-packing/run-tail-01/aop_d1_round01`.
- Reproducer: `tools/probe_aop_run_tail_extremizer.py`.
- Exact scope is only the $24$ registered triples, all satisfying
  $0\le u-r\le7$. No optimizer theorem, asymptotic statement, cylinder
  deficit, or cycle exclusion follows from this computation.
