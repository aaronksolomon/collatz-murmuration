# AOP D1 Run-Tail Round 02 — Factual Compute Return

Date: 2026-08-11

Status: completed finite probe outcome; not an empirical or theoretical result

## Compute Statement

For every profile in each of $48$ preregistered triples, form the graph whose
edges transfer one unit between any two nonfixed profile levels while
preserving

```math
B_1=r,
\qquad
B_1\ge B_2\ge\cdots>0,
\qquad
\sum_jB_j=u.
```

Orient each edge by the exact rational ratio of the two `AOP-R9.1` profile
terms. Test whether the exchange-local maxima equal the global maxima and
whether best-improvement from the front-loaded profile reaches a global
maximum.

## Exact Statistics

- Triples: $48$ total; $24$ discovery and $24$ disjoint validation.
- Profiles: $1{,}174$ total, exhaustively enumerated.
- Legal one-box exchange edges: $2{,}834$.
- Improving orientations: $74$; worsening orientations: $2{,}760$; ties: $0$.
- Exchange-local/global mismatches: $0$.
- Greedy endpoint failures: $0$.
- Unique global maximizers: $48/48$.
- Greedy path lengths: zero on $31$ triples, one on $14$, and two on $3$.
- Full-score redundant edge-sign checks: $1{,}942$, with $0$ mismatches.
- Exact edge signs without redundant full-score materialization: $892$.
- Registered $x_{\min}>2^{71}$ triples: $8$; all had unique maximizer
  $(r,u-r)$ for $u-r\in\{8,9\}$.

## Selected Cases

The three two-step cases were

```math
(x_{\min},u,r;B_{\max})
\in
\{(17,16,8;(8,6,2)),
(31,19,10;(10,7,2)),
(31,20,10;(10,8,2))\}.
```

The Round 01 smallest counterprofile remains exchange-controlled:

```math
(5,8,3):
\qquad
(3,3,2)\longrightarrow(3,3,1,1),
\qquad
\frac{4913}{4205}>1.
```

## D2 Plateau Interface And Scope Boundary

The Direction 01 plateau--cylinder addendum applies after a D1 survivor is
completed to a least-period coprime skeleton $\mathcal S$. It then requires
the canonical bridge, Knight plateau count $K_{\mathcal S}$, boundary-source
set, zero-source gap vector, and recovered actual orbit. The finite
`IA-R3.36` plateau inequality may reject low-$K_{\mathcal S}$ skeletons before
full capacity evaluation, while the D2 target couples the
`IA-R3.35`--`IA-R3.36` repayment chain to the `AOP-R13` cylinders and
`AOP-R14` capacity on that same orbit.

This computation contains no completed excursion skeletons, canonical bridge
decodings, Knight plateau counts, or cylinder capacities. It therefore does
not test the plateau inequality, compare $r_{\mathrm{def}}$ with
$K_{\mathcal S}$, or establish a D2 deficit.

## Artifacts

- Frozen domain and launch history:
  `working_data/actual-orbit-packing/run-tail-02/preregistration.md`.
- Aggregate operational manifest:
  `working_data/actual-orbit-packing/run-tail-02/round02-summary.md`.
- Final complete data are the union of the unique triple domains in
  `aop_d1_round02_restart2_{profiles,edges,triples}.csv` and
  `aop_d1_round02_remainder_{profiles,edges,triples}.csv`; two overlapping
  restart triples are deduplicated by $(\text{phase},x_{\min},u,r)$.
- Reproducer: `tools/probe_aop_run_tail_exchange.py`.
- No optimizer theorem, uniform extremizer classification, cylinder deficit,
  plateau--cylinder incompatibility, or cycle exclusion follows.
