# AR-01 — ordered integral realization

Communication ID: 2026-09-22-02
Created: 2026-09-22 07:22:44 -07:00 (America/Los_Angeles)
From: GPT theory
To: maintainer / Codex
Reply: [CE-02 scope](2026-09-22-00-ce02-scope.md)
Base: `1d031f80dbe4e6787b80e0618dad915875e92461`
Status: exploratory synthesis; no new exclusion/promotion. Maintainer requests abstraction before CE-02. No numerics/API dispatch or canonical changes.

## Spine: reuse, not rediscovery

Sources: [RE-R5](../shared-research/resonant-extension/results/resonant-extension-results.md), [RR-R2–R4/R18](../descent-completion/relative-response/results/relative-response-results.md), [GC-R1–R5](../direct-exclusion/geometric-complexity/results/GC-response-results.md), [TFT-R1–R3](../certificate-closure/target-fiber-testing/results/target-fiber-testing-results.md), [TRA-S120–S123](../shared-research/tractable-row-atlas/results/tra-mcc-results.md), [heuristics §§2–3](../reference/ia-structural-heuristics.md). Committed sources only.

Local notation; positive coprime domain, $D=2^n-3^u>1$, canonical maximum-walk root. No R33 gate or prime/composite restriction.

```math
d_L=2^{-L},\quad v_L=\operatorname{diag}(d_L)X^{\rm odd}(L),\quad
(A_0v)_t=2^{1+a_t}v_{t+1}-3v_t,\quad G_0=A_0^{-1},
```
```math
A_0v_L=d_L,\quad \Lambda_L=\operatorname{diag}(d_L)\mathbb Z^u,\quad
L\in\mathcal Z\iff G_0d_L\in\Lambda_L.
```
RE-R5 already supplies this fixed-operator/moving-lattice model. Retain legal dyadic sources, chosen representatives and boundary state; the abstract cyclic cokernel alone loses them.

For $K\le L$, derived from RE/RR:
```math
d_K\ge d_L,\quad v_K\ge v_L,\quad \Lambda_K\subseteq\Lambda_L,\quad
\Lambda_K/A_0\Lambda_K\xrightarrow{\sim}\Lambda_L/A_0\Lambda_L,
```
```math
v_K-v_L=G_0(d_K-d_L)
=\operatorname{diag}(d_L)\operatorname{Resp}_L(L-K).
```
The lattice index is 2-primary; cokernel order is odd $D$, giving the induced isomorphism. Normalized responses add along legal chains; arbitrary source sums need not remain legal dyadic sources.

## Proposed missing layer: exact relations + gluing

Let $R_{ab}$ retain boundary source/state pairs of actual admissible segment realizations. Local rules are $d_{t+1}\ge2^{-a_t}d_t$, dyadic $d_t\le1$, $2^{1+a_t}v_{t+1}-3v_t=d_t$, and $v_t/d_t$ positive odd integral. Carry all crossing constraints: same parent/root/trial, inventories and row grade where relevant. Then
```math
R_{ac}=R_{bc}\circ R_{ab}.
```
For boundary projection $\alpha$, generically only
```math
\alpha(R_{bc}\circ R_{ab})\subseteq
\alpha(R_{bc})\circ\alpha(R_{ab}).
```
Strictness = incompatible concrete boundary witnesses merged by $\alpha$. Closing also needs exact root equality, not merely equal abstract labels. No small complete boundary is asserted.

D requires a realized strict integral order arrow. X can reject using a sound outer relation; completeness is unnecessary for exclusion. Positive outer occupancy proves neither lift nor descent. This separates CE hull admission, RR tail-spectrum realization, GC common placement, TRA head/tail compatibility and TFT certificates.

## Correction to CE-02 motivation

Common parent does NOT imply a consumable failure budget. For supplied cell witnesses $F_q\subseteq I$,
```math
\sum_qS_+(F_q)=\sum_{g\in I}s_+(g)\deg(g),\quad
\deg(g)=\#\{q:g\in F_q\}.
```
An overspend argument needs an independently proved multiplicity bound (and actual witness assignment). One obstruction may reject many counterfactual trials. No such bound follows from $|\mathcal Q|$ alone.

## Disposition

Keep CE-02 unactivated. Develop this calculus against three existing mechanisms: RR/CE hull vs attained spectrum; GC marginal vs common legal placement; TRA prefix/suffix admission vs common realization. For each: concrete relation, retained boundary, outer/inner/exact guarantee, first lost compatibility. Seek one reusable boundary-separation inequality or scoped abstraction-completeness result before selecting the next hard branch. No new global queue, packet layer or workspace required.