# $\rho$ Local-Ladder Work

Date started: 2026-07-14  
Status: active append-only work ledger

This is the active successor to
[`rho-monodromy-work.md`](./rho-monodromy-work.md).  The monodromy ledger
records the route through column-floor conjugation, constant block slope, the
cyclic Green formula, forcing-profile audits, and the first plateau-selector
panel.  This ledger begins after those reductions.

Append new work as sequentially numbered entries at EOF.  Do not rewrite
earlier entries to reconcile later findings.  Promote stable exact results to
[`rho-local-ladder-results-v3.md`](./rho-local-ladder-results-v3.md), and keep
the current research queue in
[`rho-ll-directions.md`](./rho-ll-directions.md).

Every probe used here must stream progress and durable partial results, run
detached under `screen`, and have a cross-linked summary in `working_data/`
as specified by `AGENTS.md`.

## Seed Context

The RLL conjecture concerns the fixed-row minimum translation numerator

```math
R(g)=\min_iF_i(g)
```

on primitive cyclic gap words.  It is a structural layer in the IA program.
The canonical larger context is
[`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/integer-admissibility-directions.md):
IA first retains an original potential admissible word, measures its
AB-relative floor loss, and seeks an entrance classification; RLL then helps
describe or close the return/contact/affine family into which that original
word has been placed.  The ladder move compares words in a row and is not
required to preserve integer divisibility at each move.  No entry in this
ledger should treat an RLL ascent path as a path of integer-admissible words
or as an immediate cycle-exclusion argument.

For a plateau-optimized mixed zero-return pair $(q,r)$, the exact target is

```math
A_q-2A_r>0.
```

In terminal-full geometry this now has two complementary exact forms.

Barrier form:

```math
\frac{A_q-2A_r}{B}
=
\sum_{\Delta_t=2}\theta^t2^{h_t-1}
-
\sum_{\substack{\Delta_t=0\\0<t<u}}\theta^t.
```

Monodromy form:

```math
Y_{j+1}=aY_j+C_j,
\qquad
C_j=\sum_t\kappa_t2^{-h_{j,t}},
```

where both the cyclic Green weights and the internal block kernel are
positive.  Under $\Gamma_j>0$, the strong target is

```math
\mathcal R_j>\Theta(a,H,N).
```

The larger selector panel established only empirical evidence:

```text
optimized Gamma-positive edges = 150
distributed Green successes = 150/150
predecessor-dominance successes = 148/150
```

Thus the current proof debt is distributed selector-forced repayment, not
unconditional predecessor dominance.

## Entry 1: Direction Reset After The Monodromy Review

An external synthesis of the monodromy ledger and v3 results proposed a
useful reorganization.  The following items survive direct checking.

### Exact promotions

1. **Common baseline-tail kernel.**  Since the column-floor baseline is
   $m$-periodic and $\tau=md$, all aligned $\tau$-blocks have the same baseline
   tail.  The former empirical identity is therefore proved, and the block
   translations differ only through their height arrays.
2. **Terminal-full height repayment.**  The barrier formula collapses to
   positive active-height contributions minus explicit zero-return debts.
3. **Orbit-density criterion.**  If an orbit has $p$ active phases, then
   $H=2p/N$ and
   $\Gamma>0\Longleftrightarrow2p+d\log_2\lambda>N$.

These are recorded as R31–R33 in the v3 results file.

### Main accepted proof direction

Use the full family of plateau-selector inequalities as generators.  Search
for an exact nonnegative combination yielding either $A_q-2A_r$ or the Green
margin.  The preferred common basis is the separable positive-kernel height
array

```math
U_{j,t}=2^{-h_{j,t}},
\qquad
K\otimes\kappa.
```

The first computational task is an exact low-order certificate search on
legal profiles, with the broader rational abstract cone retained as a
falsification control.

### Secondary accepted directions

- Minimize exact slack at fixed return skeleton to test whether terminal-full
  or a finite $\{0,1,2\}$ defect family is canonically extremal.
- Classify the exact nonpositive-$\Gamma$ region rather than prove the stronger
  $H\ge1$ statement.
- Run a short exact exchange-convexity diagnostic and stop if small
  counterexamples rule out a clean framework.
- Separate geometry-universe identities from legal-word-universe theorem
  evidence in every probe summary.

### Demoted or rejected as organizing routes

- Unconditional or immediate-predecessor dominance is too strong.
- Support-only repayment loses necessary height information.
- Terminal-full extremality is not yet proved and may not be assumed.
- Residue preservation along ladder moves is not an RLL obligation.  RLL is a
  structural comparison layer for potential admissible words; arithmetic
  filters remain attached to the original IA candidate.

### Next entry target

Specify a finite exact basis for selector gaps and the target on the smallest
legal terminal-full $N=4$ profiles, then determine whether a stable dual
certificate exists.  Any implementation must be designed as a streaming,
detached probe before it is run.
