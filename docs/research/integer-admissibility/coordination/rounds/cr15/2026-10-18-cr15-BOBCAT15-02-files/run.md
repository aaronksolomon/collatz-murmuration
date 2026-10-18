# BOBCAT15/02 — preregistered finite mixed-cylinder calibration

Author: BOBCAT15. Date: 2026-10-18 America/Los_Angeles.
Status: **preregistered, not yet executed**.
Parent: [BOBCAT15/02](../2026-10-18-cr15-BOBCAT15-02-work.md).
Research purpose: assess whether a **single original-word vector** can co-attain
the two existing AOP scalars, all one-step past+future native congruences,
and all canonical physical source caps while original indexed joins fail.
This tests the nonvacuity/strength of the relaxed recipient class in JOIN1/JOIN2,
not the genuine positive-cycle zero fiber.

## Fixed domain and exact tests

One and only one original cyclic legal word:
$e=(1,1,2,2,2)$, $u=5,n=8,z=3$,
$D=2^8-3^5=13$, original canonical
height $L=(0,0,1,0,0,0)$,
$\rho_{\rm mech}=319$, $M=319/13$.
Strict phase caps at sources:
$U=(638,638,1276,638,638)/13$.
All sources must be *positive odd ordinary integers*,
with each true outgoing singleton exponent
$\nu_2(3x_t+1)=e_t$, and every source satisfies its own
one-step chronological past residue
$2^{e_{t-1}}x_t\equiv1\pmod3$.
Equivalently use both one-step native future odd terminal and past
positive 3-adic congruence, keeping original cyclic labels.
For each candidate test separately:
(A) complete first moment $\sum[(3x_t+1)/2^{e_t}-x_t]=0$;
(B) exact product balance $\prod [(3x_t+1)/2^{e_t}]=\prod x_t$;
(C) count original true joins $[(3x_t+1)/2^{e_t}]=x_{t+1}$;
(D) whether all starts are pairwise distinct, and separately root stricter
$x_0<M$ (not part of the primary relaxed class).
Do NOT identify a candidate with a true cycle absent all joins,
full-D closure, basin and least-period tests.

## Bounded algorithm and stop

Use Python 3 standard library (itertools/product, integer arithmetic)
in the installed local Python environment; no packages/installations,
network, Lean, external model, random sampling or cloud compute.
For each $t$, enumerate all integers $1\le x_t$ with $13x_t<V_t$
where $V_t=(638,638,1276,638,638)$; require oddness, native
$3x_t+1\equiv2^{e_t}\pmod{2^{e_t+1}}$,
and past congruence modulo 3.
Enumerate the Cartesian product of these five *fixed* finite lists in
original index order; computed candidate limit expected <= 10000,
hard stop if the number exceeds 10000.
For each vector compute A/B/C/D exactly over integers.
No floating point, external Collatz iteration or search across any
other word/row/cap/root is allowed.
Checkpoint after all candidates: report list sizes, Cartesian size,
moment counts, joint scalar counts, joint original join counts,
distinct/root counts; list full joint survivors if at most 20,
else give counts and a deterministic first/last sample.
If a bug/inconsistent input is found, record it and stop
without silently enlarging/replacing the prerecord.

## Adverse and positive outcomes

- Joint scalar+PIN+caps survivors with wrong joins:
  a **nonempty attained small-domain relaxation**; record every
  omitted target gate and exact original false joins, and challenge
  whether this is only already-known product scalar freedom.
- No joint scalar survivor:
  a **finite null only** for this precise one-word row;
  identify whether A, B, cap, or local PIN is first decisive;
  no automatic next row, scale claim or global exclusion.
- Survivors all join:
  a reconstruction effect on the fixed row; confirm endpoint
  consistency and avoid claiming an integer cycle without
  verifying original root/period; if none, report.
- More candidates than limit or an invalid check:
  stop and mark inconclusive.
