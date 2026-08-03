# Prefix No-Drop Ceiling — Directions

Date: 2026-07-15

Status: frozen direction epoch; superseded 2026-08-02 by
[`ut-directions-02.md`](./ut-directions-02.md)

This file governs forward work on excluding least-start unbounded Collatz
trajectories through one-sided prefix and excursion constraints.  Established
claims are stated in
[`unbounded-trajectories-results.md`](../unbounded-trajectories-results.md), and
chronological derivations and probe history are preserved in
[`unbounded-trajectories-work-02.md`](../unbounded-trajectories-work-02.md),
with the closed first volume at
[`unbounded-trajectories-work.md`](../unbounded-trajectories-work.md).

## 1. Objective And Scope

For a finite parity word $w$ of length $n$ with $u$ one-bits,

```math
T_w(x_0)=\frac{3^ux_0+\rho(w)}{2^n}.
```

If $D=2^n-3^u>0$ and the window does not drop below its start, then

```math
x_0\le\frac{\rho(w)}{D}.
```

The program asks whether every hypothetical least-start unbounded trajectory
must expose enough useful positive-denominator windows to force either:

```math
\text{cumulative one-sided loss and descent},
```

or

```math
\text{rigidity incompatible with a nonperiodic integer trajectory}.
```

This is not a direct extension of the cycle proof.  Cycles supply periodic
closure and a global row; an unbounded trajectory first requires a window-
selection theorem.

## 2. Current Comparison Object

For each positive-denominator prefix time $t$, define

```math
P_t(w)=\frac{\rho(w[:t])}{2^t-3^{u_t}},
```

and, for the declared prefix set $\mathcal S(w)$,

```math
F_{\mathrm{eff}}(w)
=
\min_{t\in\mathcal S(w)}P_t(w).
```

The raw endpoint ceiling is not the right extremal object: boundary-artifact
words beat AB in finite exhaustive panels.  The current comparison object is
$F_{\mathrm{eff}}$.  AB/mechanical words serve only as a candidate compressed
envelope for this quantity; they are not proposed as the expected shape of an
integer trajectory.

The exact active-limiter split

```math
F_{\mathrm{AB}}-F_{\mathrm{eff}}(w)
=
\mathcal D_{\mathrm{act}}(w)+\mathcal M_{\mathrm{lim}}(w)
```

is retained as accounting on the shared prefix domain.  Limiter migration is
nonnegative.  Active compression can be negative and must not be treated as a
monotone obstruction without an additional inequality.

## 3. Current Theorem Sequence

### U1 — Effective AB extremality or replacement envelope

Prove or falsify that an explicitly rooted ending-zero AB/mechanical boundary
class maximizes $F_{\mathrm{eff}}$ in every relevant row.  If false, identify
the correct finite Christoffel/mechanical boundary class.  A quantitative form
should measure loss using prefix transport, limiter positions, or a Green-
weighted displacement rather than raw Hamming distance alone.

### U2 — Useful-window supply

Prove that every least-start unbounded trajectory contains infinitely many
selected positive-denominator windows to which the effective ceiling applies.
The selection rule must be deterministic and compatible with overlapping or
nested excursions.

### U3 — Cumulative descent

For the selected windows, prove that repeated positive effective loss combines
into an actual return below the least start.  The natural observable is

```math
-\log\frac{F_{\mathrm{eff}}(w)}{F_{\mathrm{AB}}},
```

but additivity or bounded overlap must be proved rather than inferred from a
finite panel.

### U4 — Loss-avoidance rigidity

If cumulative loss does not force descent, show that the selected windows have
coherent limiter, phase, prefix-count, Green-response, and cylinder-residue
data across scales.  The target is not literal AB similarity; it is rigidity of
the sequence of near-optimal comparison-envelope phases.

### U5 — Arithmetic contradiction or exact recurrence

Prove that the rigid branch either violates nested parity-cylinder compatibility
or repeats an accelerated state and phase exactly.  Shallow residue agreement
or repeated summary keys are insufficient.

An exact repeat produces a cycle candidate.  Its exclusion is a separate
interface and must invoke a cycle theorem under its proved hypotheses.

## 4. Interface With Current IA

The July IA program is an obstruction-first cycle program.  Its reusable inputs
here are:

- affine word and translation-numerator identities;
- parity-cylinder residues and nested dyadic addresses;
- AB comparison-envelope and Green-response methods;
- the imported verified-basin ceiling $X_{\mathrm{known}}$.

The following are not presently transferable without a new theorem:

- cyclic rotation invariance as a finite-window selection principle;
- canonical AB-rooted cycle loss and its legal bridge language;
- sparse cycle-residue nonattainment;
- the conditional AB parent-anchor obstruction;
- any claim that current IA universally excludes the cycle produced by U5.

The verified basin is useful only after the unbounded argument proves an actual
entry below $X_{\mathrm{known}}$; a small effective ceiling is not itself an
orbit value.

## 5. Directed Computation

Computation should answer one stated structural question, such as:

1. find a minimal counterexample to an explicit U1 boundary convention;
2. verify an exact limiter or Green accounting identity;
3. test a deterministic U2 window-selection rule;
4. measure whether a proposed cumulative-loss inequality survives overlap;
5. falsify a proposed U4 rigidity certificate with a minimal witness.

Every run must retain its exact domain, selection policy, raw records, logs,
and factual summary under `working_data/unbounded_trajectories/`.  Compute
reports should not choose the proof architecture or describe sampled windows
as universal trajectory survivors.

## 6. Immediate Work Order

1. State a proof-facing ending-zero boundary convention for U1.
2. Decide whether the existing $n\le32$ exact panel covers that convention or
   requires a corrected finite rerun.
3. Formulate one deterministic useful-window selection candidate for U2.
4. Derive the exact overlap bookkeeping required by U3 before expanding loss
   panels.
5. Specify a falsifiable multiscale certificate for U4 using exact residues,
   limiter phases, and prefix transport.
6. Keep U5 conditional on the cycle theorem actually available when exact
   recurrence is reached.

## 7. Governing Sources

- [`unbounded-trajectories-results.md`](../unbounded-trajectories-results.md) —
  exact identities, finite results, falsifications, and status table.
- [`unbounded-trajectories-work-02.md`](../unbounded-trajectories-work-02.md) —
  active append-only work ledger.
- [`unbounded-trajectories-work.md`](../unbounded-trajectories-work.md) — closed
  first ledger volume through the IA reorientation.
- [`archive/prefix-no-drop-ceiling-program-2026-07-07.md`](../archive/prefix-no-drop-ceiling-program-2026-07-07.md)
  — archived initial GPT assessment, probe plan, and first probe reports.
- [`../integer-admissibility/integer-admissibility-directions.md`](../../integer-admissibility/integer-admissibility-directions.md)
  — current IA cycle-program orientation.
- [`../integer-admissibility/ia-current-debt-matrix.md`](../../integer-admissibility/ia-current-debt-matrix.md)
  — current cycle-interface and closure debts.
