# Unbounded Trajectories — Work Ledger 02

Date opened: 2026-07-15

Status: active append-only work ledger

This is the active successor to
[`unbounded-trajectories-work.md`](./unbounded-trajectories-work.md).  The first
volume remains the historical record through the initial prefix-ceiling probes,
AB-envelope correction, active-limiter accounting round, and IA
reorientation.

New entries begin with `Entry 1` and are appended sequentially at EOF.  Exact
claims and bounded computational results are promoted to
[`unbounded-trajectories-results.md`](./unbounded-trajectories-results.md);
forward strategy is maintained in
[`prefix-no-drop-ceiling-directions.md`](./prefix-no-drop-ceiling-directions.md).
Raw probe records and factual summaries remain under
`working_data/unbounded_trajectories/`.

## Seed Context

### Problem

For a finite parity word $w$ of length $n$ with $u$ one-bits,

```math
T_w(x_0)=\frac{3^ux_0+\rho(w)}{2^n}.
```

At every positive-denominator prefix time $t$, define

```math
D_t=2^t-3^{u_t}>0,
\qquad
P_t(w)=\frac{\rho(w[:t])}{D_t}.
```

For the declared prefix set $\mathcal S(w)$,

```math
F_{\mathrm{eff}}(w)
=
\min_{t\in\mathcal S(w)}P_t(w).
```

If all selected prefixes remain above the window start, then
$x_0\le F_{\mathrm{eff}}(w)$.  The objective is to turn useful windows from a
hypothetical least-start unbounded trajectory into either cumulative descent
or rigidity incompatible with a nonperiodic integer orbit.

### Established Inputs

The governing results file records:

- the prefix affine identity and positive-denominator ceiling;
- the effective no-drop implication;
- the active-limiter accounting identity on its shared prefix domain;
- prefix-cylinder pinning modulo $2^n$;
- the exact finite effective-extremality census on $43$ declared rows;
- the five-seed loss-avoidance panel;
- the handoff smoke diagnostic and active-limiter sign calibration.

Two corrections are fixed:

1. raw endpoint ceiling is not AB-extremal because of finite boundary
   artifacts; $F_{\mathrm{eff}}$ is the surviving comparison quantity;
2. limiter migration is nonnegative, but the active-compression term can be
   negative and is not a monotone obstruction without another inequality.

No established result excludes an unbounded trajectory.

### IA Boundary

Current IA supplies reusable affine, parity-cylinder, AB-envelope, and Green-
response infrastructure.  Its canonical rooted cycle loss, legal bridge
language, and sparse residue nonattainment are cycle-specific.  An exact
state/phase repeat obtained here creates a cycle candidate; its discharge
depends on a cycle theorem proved for that candidate's class.

The verified basin $X_{\mathrm{known}}$ becomes relevant only after an actual
trajectory entry below it is proved.  A small effective ceiling is a constraint
on the window start, not itself an attained orbit value.

### Current Work Order

1. State a proof-facing ending-zero boundary convention for effective AB or
   replacement-envelope extremality.
2. Determine whether the existing $n\le32$ exact panel certifies that precise
   convention or requires a corrected finite rerun.
3. Formulate one deterministic useful-window selection rule for a least-start
   unbounded trajectory.
4. Derive exact overlap bookkeeping before treating effective losses as
   cumulative.
5. Specify a falsifiable multiscale rigidity certificate using limiter phases,
   prefix transport, and exact nested residues.
6. Keep any terminal cycle handoff conditional on the cycle theorem actually
   available.

### Computation Discipline

Each computation must answer one stated structural question and preserve its
exact domain, selection policy, streamed records, logs, and factual summary.
Do not use a compute entry to choose the proof architecture.  Add one compact
ledger entry after a computation round is complete, not one entry per run.
