# Unbounded Trajectories — Results

Date: 2026-07-15

Status: standalone exact and empirical result summary; no unbounded-trajectory
exclusion theorem is claimed

This file records the established finite-window algebra and the bounded
computational results of the unbounded-trajectory thread.  Forward strategy
lives in
[`prefix-no-drop-ceiling-directions.md`](./prefix-no-drop-ceiling-directions.md),
and chronological derivations and probe history live in
[`unbounded-trajectories-work-02.md`](./unbounded-trajectories-work-02.md),
with the first volume preserved in
[`unbounded-trajectories-work.md`](./unbounded-trajectories-work.md).

## 1. Scope And Relation To Integer Admissibility

The IA program studies periodic closure and integer admissibility of a complete
cycle word.  This thread instead studies one-sided finite prefixes and
excursion windows of a hypothetical least-start unbounded trajectory.  The
cycle denominator and translation-numerator algebra transfer exactly, but
cyclic minimax, rotation closure, canonical AB-rooted loss, and the present IA
obstruction targets do not automatically transfer.

The AB word is used here only as a finite-row comparison envelope.  No result
below says that an integer trajectory should resemble AB.  Likewise, a future
cycle-like handoff would produce a cycle candidate; it would still require a
proved cycle-exclusion theorem whose hypotheses cover that candidate.  The
current IA program does not yet supply universal cycle exclusion.

## 2. Exact Finite-Window Results

### U-R1 — Prefix Affine Identity

Let $w\in\{0,1\}^n$ contain $u$ one-bits.  For the accelerated Collatz
branches, the endpoint after following $w$ from $x_0$ is

```math
x_n=T_w(x_0)=\frac{3^ux_0+\rho(w)}{2^n}.
```

**Status:** Proved by branch composition.

### U-R2 — Positive-Denominator No-Drop Ceiling

Let

```math
D=2^n-3^u>0.
```

Then

```math
x_n\ge x_0
\quad\Longleftrightarrow\quad
x_0\le \frac{\rho(w)}{D}.
```

Thus the rational fixed coordinate $\rho(w)/D$ is a one-sided ceiling for any
positive-denominator window that does not drop below its starting value.  This
is an inequality, not the cycle closure equation.

**Status:** Proved by rearranging U-R1.

### U-R3 — Effective No-Drop Ceiling

For each prefix $w[:t]$, let $u_t$ be its one-count and define

```math
D_t=2^t-3^{u_t},
\qquad
P_t(w)=\frac{\rho(w[:t])}{D_t}
\quad(D_t>0).
```

For a nonempty selected set $\mathcal S(w)$ of positive-denominator prefix
times, put

```math
F_{\mathrm{eff}}(w)
=
\min_{t\in\mathcal S(w)}P_t(w).
```

If every prefix indexed by $\mathcal S(w)$ stays at or above the window start
$x_0$, then

```math
x_0\le F_{\mathrm{eff}}(w).
```

**Status:** Proved by applying U-R2 at every selected prefix and taking the
minimum.

### U-R4 — Active-Limiter Accounting Identity

Fix a same-row AB comparison word $a_*$ and set

```math
F_{\mathrm{AB}}=F_{\mathrm{eff}}(a_*),
\qquad
\mathcal L_{\mathrm{AB}}
=
\{t\in\mathcal S(a_*):P_t(a_*)=F_{\mathrm{AB}}\}.
```

Assume the shared-domain condition
$\mathcal L_{\mathrm{AB}}\subseteq\mathcal S(w)$, and define

```math
Q_{\mathrm{act}}(w)
=
\min_{t\in\mathcal L_{\mathrm{AB}}}P_t(w),
```

```math
\mathcal D_{\mathrm{act}}(w)
=
F_{\mathrm{AB}}-Q_{\mathrm{act}}(w),
\qquad
\mathcal M_{\mathrm{lim}}(w)
=
Q_{\mathrm{act}}(w)-F_{\mathrm{eff}}(w).
```

Then

```math
F_{\mathrm{AB}}-F_{\mathrm{eff}}(w)
=
\mathcal D_{\mathrm{act}}(w)+\mathcal M_{\mathrm{lim}}(w),
```

with

```math
\mathcal M_{\mathrm{lim}}(w)\ge0.
```

The compression term $\mathcal D_{\mathrm{act}}$ need not be nonnegative.
It is nonnegative only under the additional condition
$Q_{\mathrm{act}}(w)\le F_{\mathrm{AB}}$.  The July calibration contains
negative active fractions, so the earlier informal description of both terms
as automatically nonnegative is not retained.

**Status:** Proved accounting identity with the displayed shared-domain and
sign qualifications.

### U-R5 — Prefix Cylinder Pinning

Every length-$n$ parity prefix $w$ determines a unique residue

```math
x_0\equiv R(w)\pmod{2^n}
```

for integer starts realizing that prefix.  Compatible nested prefixes therefore
produce a nested sequence of dyadic residue classes.

**Status:** Imported proved parity-cylinder result.  Nested residue existence
alone does not imply eventual periodicity or state repetition.

## 3. Exact And Sampled Computational Results

### U-C1 — Raw Endpoint Ceiling Is Not The AB Extremal Object

In the first exhaustive small ending-zero panels, maximizing the raw endpoint
quantity $\rho(w)/(2^n-3^u)$ favored boundary-artifact words that front-load
zeros and cluster ones.  Replacing the endpoint value by
$F_{\mathrm{eff}}$ removed this immediate counterexample mechanism.

**Status:** Exact finite computation; the naive raw-endpoint AB-extremality
claim is falsified.

Source: [`prefix_no_drop_ceiling_ab_panel_20260707.md`](../../../working_data/unbounded_trajectories/prefix_no_drop_ceiling_ab_panel_20260707.md).

### U-C2 — Finite Effective-Extremality Census

The exact falsifier considered $349$ positive-denominator ending-zero rows with
$n\le32$.  It exhaustively tested the $43$ rows whose search domains were
within the declared $1{,}000{,}000$-word cap, skipped the other $306$, and
found no strict non-AB maximizer of $F_{\mathrm{eff}}$.

**Status:** Computer-assisted exact result on the stated $43$-row domain; it is
not a proof of U-L1 for all rows.

Source: [`prefix_ab_extremality_falsifier_n32_20260707.md`](../../../working_data/unbounded_trajectories/prefix_ab_extremality_falsifier_n32_20260707.md).

### U-C3 — Five-Seed Loss-Avoidance Panel

For the five declared starts above $10^{15}$, every run crossed relative
effective-loss thresholds $0.05$, $0.10$, $0.25$, and $0.50$.  Four crossed
all thresholds by accelerated stop $32$; the remaining start crossed them at
stop $211$.

**Status:** Exact computation for five finite trajectories and the declared
window policy; not a statement about all starts or arbitrarily long horizons.

Source: [`prefix_ab_loss_avoidance_1e15_fastfail_20260707.md`](../../../working_data/unbounded_trajectories/prefix_ab_loss_avoidance_1e15_fastfail_20260707.md).

### U-C4 — Handoff Falsifier Smoke

On three declared starts, the smoke run retained $600$ low-loss or near-AB
windows and found $223$ adjacent repeated certificate-key pairs.  Residue
agreement was shallow—at most eight or nine low bits—and no actual start value
repeated.

**Status:** Sampled diagnostic.  It neither proves nor falsifies a rigidity-to-
cycle handoff.

Source: [`prefix_ab_handoff_falsifier_smoke_screen_20260707.md`](../../../working_data/unbounded_trajectories/prefix_ab_handoff_falsifier_smoke_screen_20260707.md).

### U-C5 — Active-Limiter Calibration

Under the declared length-$20$ calibration, only four candidates had a valid
shared-domain split.  Their mean active fraction was negative and their mean
limiter-migration fraction exceeded one.  This confirms that limiter migration
is an exact accounting term but that active compression is not automatically a
nonnegative loss contribution.

**Status:** Exact finite diagnostic on four selected records; primarily a sign
and interpretation correction.

Source: [`prefix_ab_active_limiter_defect_min20_calibration_20260707.md`](../../../working_data/unbounded_trajectories/prefix_ab_active_limiter_defect_min20_calibration_20260707.md).

## 4. Open Statements

The following remain conjectures or program interfaces, not results:

| ID | Statement | Status |
|---|---|---|
| U-L1 | AB/mechanical words maximize $F_{\mathrm{eff}}$ in every relevant ending-zero row, with a quantitative loss away from the extremal class. | Open; supported only by U-C2 and smaller panels. |
| U-L2 | Every least-start unbounded trajectory supplies infinitely many useful positive-denominator effective windows. | Open selection theorem. |
| U-L3 | Repeated effective loss forces descent, while sustained loss avoidance forces structural rigidity. | Open dichotomy. |
| U-L4 | The rigid branch forces incompatible nested residues or exact state/phase recurrence. | Open arithmetic handoff. |
| U-L5 | A cycle-like recurrence produced by U-L4 lands in the proved scope of a cycle-exclusion theorem. | Open interface; current IA does not yet supply universal discharge. |

No combination of U-R1–U-R5 and U-C1–U-C5 currently excludes an unbounded
Collatz trajectory.
