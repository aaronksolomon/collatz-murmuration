# Prefix No-Drop Ceiling Program — Archived Source

Date: 2026-07-07

Status: archived 2026-07-15; superseded by the current directions and results

Purpose: define the forward prefix/excursion research program for excluding
least-start unbounded Collatz trajectories.

Current results:
[`unbounded-trajectories-results.md`](../unbounded-trajectories-results.md).

Chronological work ledger:
[`unbounded-trajectories-work.md`](../unbounded-trajectories-work.md).

## Current IA Interface

The July IA reorientation strengthens the discipline of this program but does
not close any unbounded branch.  The cycle and unbounded settings share affine
prefix arithmetic, parity-cylinder residues, AB comparison objects, and Green
response methods.  They do not share the same theorem target:

- IA studies periodic closure and exact residue nonattainment for a complete
  cycle word;
- this program must first select useful positive-denominator windows from a
  hypothetical nonperiodic trajectory and convert repeated one-sided ceiling
  constraints into descent or rigidity;
- canonical AB-rooted cycle loss and current sparse IA bridge results must not
  be applied to a finite prefix without a proved interface;
- a future cycle-like recurrence is only a handoff candidate until it lies in
  the hypotheses of an established cycle-exclusion theorem.

Computation in this folder should remain neutral: test a stated finite identity,
selection rule, extremal claim, or rigidity certificate, and record the result
without using the computation to choose the research architecture.

## Current Direction

The raw endpoint ceiling is closed as the wrong AB extremal object: finite
boundary artifacts beat AB.  The surviving comparison quantity is the
effective ceiling $F_{\mathrm{eff}}$, obtained by taking the minimum over
positive-denominator internal prefixes.  The current theorem sequence is:

1. prove or falsify AB/mechanical extremality for $F_{\mathrm{eff}}$ under an
   explicit ending-zero boundary convention;
2. prove a selection theorem supplying infinitely many useful effective
   windows from any least-start unbounded trajectory;
3. turn repeated effective loss into an actual descent inequality;
4. characterize sustained loss avoidance using limiter, phase, Green-response,
   and nested cylinder coordinates;
5. prove that the rigid branch is impossible or produces exact state/phase
   recurrence;
6. pass any genuine periodic output to whatever cycle-exclusion theorem has
   actually been proved at that time.

The active-limiter decomposition is retained only as exact accounting on its
shared prefix domain.  Limiter migration is nonnegative; active compression
can be negative and is not by itself a monotone obstruction.  Current exact
and finite claims, including this correction, are stated in the results file.

## Executive Read

The cycle proof machinery does not transfer wholesale.  The closed-loop minimax
witness, cyclic equality, reflected cyclic anchor, and global row constraint are
specific to cycle candidates.  The useful transfer is instead a prefix or
excursion analogue:

```math
x_n=\frac{3^u x_0+\rho(w)}{2^n}.
```

For a finite word $w$ of length $n$ with $u$ odd steps, set

```math
D=2^n-3^u.
```

When $D>0$, the condition $x_n\ge x_0$ is equivalent to

```math
x_0\le F(w):=\frac{\rho(w)}{2^n-3^u}.
```

For a cycle, equality gives the usual cycle root.  For a least-start unbounded
counterexample, every subcritical prefix or selected subcritical excursion that
does not drop below the start must satisfy the one-sided ceiling inequality
$x_0\le F(w)$.

The proposed replacement dictionary is:

| Cycle setting | Unbounded setting |
|---|---|
| cyclic row | finite prefix / suffix row |
| cycle root equality | no-drop ceiling inequality |
| cyclic Green kernel | prefix / Dirichlet Green kernel |
| two closed arcs | rise/descent excursion split |
| AB necklace | AB/mechanical finite word or Sturmian factor |
| integer closure | nested cylinder pinning |

## Recorded GPT-5.5 Assessment

They are not disjoint. The cycle proof machinery does not transfer wholesale,
because the closed-loop minimax witness and cyclic equality are essential there.
But several of the strongest mechanisms appear to have a natural prefix /
excursion analogue for unbounded trajectories.

The most usable bridge is this: for any finite parity prefix $w$ of length $n$,
with $u$ active/odd steps, the trajectory has an affine form

```math
x_n=\frac{3^u x_0+\rho(w)}{2^n}.
```

Let $D=2^n-3^u$.  If $D>0$, meaning the finite word is globally
descending/subcritical, then $x_n\ge x_0$ is equivalent to
$\rho(w)\ge D x_0$, or

```math
x_0\le \frac{\rho(w)}{D}.
```

For a cycle, equality gives the usual cycle root $x_0=\rho(w)/D$.  For a
least-start unbounded counterexample, every subcritical prefix must instead
satisfy the one-sided cycle-root inequality

```math
x_0\le F(w):=\frac{\rho(w)}{2^n-3^u}.
```

That is the main point of contact.  Even without periodicity, every descending
prefix has to have a cycle-like rational fixed point lying above the starting
value.

So the unbounded side might be attacked by proving that every infinite
admissible parity word contains some subcritical prefix $w$ with $F(w)<x_0$, or
more realistically, with $F(w)<X_{\mathrm{known}}$, where
$X_{\mathrm{known}}$ is the available verified-basin threshold.  Since any least
counterexample must be above the verified range, that would contradict
existence of the trajectory.

### What Transfers Directly

**1. Recurrence + Green kernel.**  The Green kernel should still be relevant,
but the operator changes.  In the cycle proof, the Green kernel is cyclic:
perturbations wrap around a closed necklace.  For unbounded trajectories, the
corresponding object is a prefix Green kernel or half-line Green kernel.
Instead of solving a cyclic inverse problem, one studies how local parity
perturbations affect the translation numerator $\rho(w)$, the profile, and the
no-drop inequality $x_t\ge x_0$ for all $t$.

The same recurrence machinery should measure
$\text{AB-prefix profile}-\text{actual prefix profile}$ or
$F(w_{\mathrm{AB}})-F(w)$, rather than cyclic floor loss.

**2. Integer shadow / pinning.**  Every finite parity prefix determines a
residue class $x_0\equiv r_w\pmod{2^n}$.  A putative least unbounded trajectory
therefore chooses an infinite nested chain of parity cylinders
$x_0\equiv r_{w_n}\pmod{2^n}$.  The analogous target is:

> If an infinite counterexample stays close to the AB extremal envelope for
> many prefixes, then its nested residue cylinders become pinned to a small set
> of incompatible addresses.

**3. AB mechanical word.**  The AB word may still be extremal, but the statement
changes.  For cycles, AB maximizes the cyclic floor / gives the minimax
reference.  For unbounded trajectories, the needed analogue is:

```math
F(w)\le F_{\mathrm{AB}}(n,u)
```

for suitable subcritical rows, perhaps with defect penalties

```math
F(w)\le F_{\mathrm{AB}}(n,u)-\operatorname{Defect}(w).
```

Then each subcritical row has an extremal no-drop prefix.  Non-AB-like prefixes
pay Green-kernel defect, while sufficiently AB-like prefixes enter the integer
pinning / shadow regime.

**4. Beatty / gap words.**  A putative unbounded trajectory wants to maximize
growth while avoiding a fall below its start.  This is an extremal scheduling
problem: place the `1`s among `0`s so that the trajectory gains height but the
compensating descent is delayed and softened.  This is the setting where
mechanical words and Beatty sequences naturally appear.

**5. Two-arc split.**  The cyclic two-arc split should become an excursion
split: a rise arc where local density of `1`s is supercritical, followed by a
descent arc where enough `0`s appear to bring the density back toward or below
critical.  A useful theorem would say that every admissible infinite parity word
with infinitely many `0`s decomposes into rise/descent excursions, each of which
either forces return below the starting floor or must be AB/mechanical to high
accuracy.

### Proposed Proof Architecture

- U0 - Prefix affine recurrence:
  $x_n=(3^u x_0+\rho(w))/2^n$.
- U1 - Prefix no-drop ceiling: if $x_t\ge x_0$ for all $t$ and
  $D=2^n-3^u>0$, then $x_0\le \rho(w)/D$.
- U2 - AB effective-prefix extremal theorem: for each relevant subcritical row
  $(n,u)$, the AB/mechanical boundary class maximizes $F_{\mathrm{eff}}$ among
  ending-zero words, up to explicit boundary terms.
- U3 - Green defect penalty: if $w$ is not AB-local, then
  $F_{\mathrm{eff}}(w)\le
  F_{\mathrm{eff}}(w_{\mathrm{AB}})-\operatorname{penalty}(w)$.
- U4 - AB-local pinning: if $w$ is AB-local enough to avoid the defect penalty,
  then the parity-cylinder residue $r_w\bmod 2^n$ is pinned to a narrow
  integer-shadow set.
- U5 - Excursion recurrence: any infinite unbounded word with infinitely many
  zeros contains repeated subcritical descent prefixes or descent suffixes.
- U6 - Forced ceiling drop: along one such prefix/excursion,
  $F_{\mathrm{eff}}(w)<X_{\mathrm{known}}$, contradicting
  $x_0>X_{\mathrm{known}}$.

## Major Obstruction

The algebraic transfer is straightforward.  The hard part is proving that a
putative unbounded trajectory exposes the right kind of subcritical prefix or
window.  A counterexample can try to keep many prefixes supercritical:

```math
3^u\ge 2^n.
```

For those prefixes $D\le0$, so the fixed-point ceiling is not the right object.
The missing theorem is therefore an infinite-word excursion selection theorem:

> Any admissible infinite Collatz parity word with infinitely many `0`s must
> contain subcritical prefixes or subcritical excursions often enough that the
> prefix-ceiling argument applies.

A sharper target is a record-excursion lemma: from a least value $x_0$, every
later record-high phase should contain a selected suffix ending in `0` whose
density is subcritical enough to define a no-drop ceiling.  Among such suffixes,
the AB/mechanical suffix should maximize the ceiling.  This shifts the problem
from arbitrary prefixes to adaptively selected suffixes ending in `0`.

## First Computation Test

Compute

```math
F(w)=\frac{\rho(w)}{2^n-3^u}
```

over all subcritical prefixes and suffixes ending in `0`, for:

1. long actual Collatz prefixes;
2. synthetic admissible parity cylinders;
3. the AB/Beatty arrangement for the same row $(n,u)$ whenever the row is in
   the AB block range.

The first question is whether AB again appears as the extremal ceiling:

```math
F(w)\le F_{\mathrm{AB}}(n,u)
```

or whether counterexamples appear immediately.  A counterexample would not kill
the whole unbounded program, but it would force the extremal object to be
different from the cyclic AB word or require boundary-conditioned variants.

## Evaluation Plan

1. Implement exact finite-word ceiling helpers:
   $\rho(w)$, $D=2^n-3^u$, and $F(w)$ for positive denominator.
2. Add a probe that scans a supplied word for subcritical prefixes and
   suffixes ending in `0`, writes durable CSV output, and prints streaming
   progress.
3. Add a small exhaustive synthetic mode for rows $(n,u)$ where
   `math.comb(n, u)` is modest.  This is the quickest way to falsify naive AB
   extremality.
4. Compare each row's maximum synthetic ceiling against the rooted AB word and
   all cyclic shifts of the AB word.  If AB is not globally extremal, classify
   the winning word by boundary condition, first/last bit, and zero-run/one-run
   structure.
5. Only after the small-row read is favorable, move to actual long trajectory
   windows and detached `screen` runs under `working_data/`.

Immediate interpretation rule:

- **AB wins or nearly wins in small rows:** the transfer is worth a serious
  prefix Green-kernel / defect-penalty formulation.
- **AB loses systematically by boundary type:** replace cyclic AB by a finite
  Christoffel / mechanical word with boundary constraints.
- **AB loses chaotically:** the cycle machinery is probably not the right
  extremal model for unbounded excursions, though integer-cylinder pinning may
  still be useful.

## Smoke Probe Read - 2026-07-07

Implemented first-pass helpers in `collatz.prefix_ceiling` and the streaming
probe `tools/probe_prefix_no_drop_ceiling.py`.

Detached smoke run:

```text
screen -dmS prefix_ceiling_large_smoke /bin/zsh working_data/run_prefix_no_drop_ceiling_smoke_20260707.zsh
```

Outputs:

- `working_data/unbounded_trajectories/prefix_no_drop_ceiling_smoke_20260707.csv`
- `working_data/unbounded_trajectories/prefix_no_drop_ceiling_smoke_20260707.md`
- `working_data/unbounded_trajectories/prefix_no_drop_ceiling_smoke_20260707.stdout.log`
- `working_data/unbounded_trajectories/prefix_no_drop_ceiling_smoke_20260707.stderr.log`

Large-start trajectory rows:

| seed | steps | effective best window | effective ceiling | limiting prefix |
|---:|---:|---:|---:|---:|
| `10000000027` | 512 | `[3,68)` | `125260054983037966979/420491770248316829` | full window |
| `10000000123` | 512 | `[0,8)` | `319/13` | full window |
| `1234567891011` | 512 | `[205,232)` | `334944719/5077565` | full window |

AB panel:

Raw endpoint ceiling is not AB-extremized: the exhaustive winner front-loads
zeros, clusters ones, and ends in zero.  After replacing endpoint ceiling by
the effective no-drop ceiling, defined as the minimum over all subcritical
internal prefixes, the exhaustive synthetic winner matches an AB rotation in
every tested row:

| row | effective winner | effective ceiling | limiting prefix |
|---|---:|---:|---:|
| `(5,3)` | `11010` | `23/5` | `11010` |
| `(8,5)` | `11011010` | `319/13` | `11011010` |
| `(10,6)` | `1101011010` | `23/5` | `11010` |
| `(13,8)` | `1101101011010` | `14501/1631` | `1101101011010` |
| `(16,10)` | `1101101011011010` | `319/13` | `11011010` |
| `(18,11)` | `110110101101011010` | `579943/84997` | `110110101101011010` |
| `(21,13)` | `110110101101101011010` | `5805215/502829` | `110110101101101011010` |

Read: this is the first positive AB-transfer signal for the unbounded/window
program.  The relevant extremal object is not endpoint $F(w)$ alone, but the
effective no-drop ceiling

```math
F_{\mathrm{eff}}(w)=
\min_{\substack{1\le t\le |w|\\2^t>3^{u_t}}}
\frac{C_{w[:t]}}{2^t-3^{u_t}}.
```

The next target should be an AB/mechanical extremal theorem for
$F_{\mathrm{eff}}$ on finite ending-zero rows, followed by a Green-defect
penalty for non-AB-local windows.

### AB Effective-Loss Probe - 2026-07-07

Added `tools/probe_prefix_ab_effective_loss.py` to compare each trajectory
`effective_window_best` against the AB effective ceiling for the same row.  The
loss coordinate is

```math
\Delta_{\mathrm{eff}}(w)
=F_{\mathrm{eff}}(w_{\mathrm{AB}})-F_{\mathrm{eff}}(w).
```

Detached run on the $10^{15}$ panel:

```text
screen -dmS prefix_ab_loss_1e15 /bin/zsh working_data/run_prefix_ab_effective_loss_1e15_panel_20260707.zsh
```

Outputs:

- `working_data/unbounded_trajectories/prefix_ab_effective_loss_1e15_panel_20260707.csv`
- `working_data/unbounded_trajectories/prefix_ab_effective_loss_1e15_panel_20260707.md`

| seed | row | traj / AB | loss / AB | min AB Hamming | AB rotation |
|---:|---:|---:|---:|---:|---|
| `1000000000000027` | `(27,17)` | `0.61072232786494263` | `0.38927767213505737` | `8` | no |
| `1000000000000123` | `(8,5)` | `1` | `0` | `0` | yes |
| `1234567891011123` | `(27,17)` | `0.61072232786494263` | `0.38927767213505737` | `8` | no |
| `3141592653589793` | `(27,17)` | `0.61072232786494263` | `0.38927767213505737` | `8` | no |
| `9007199254740991` | `(149,94)` | `0.12066634354185729` | `0.87933365645814277` | `56` | no |

Read: this cleanly exposes the prefix/no-drop analogue of AB floor loss.  The
short `(8,5)` window is AB-extremal; the repeated `(27,17)` window has a stable
39% relative AB loss at Hamming distance 8 from the nearest AB rotation; the
long `(149,94)` window has an 88% relative loss at Hamming distance 56.
