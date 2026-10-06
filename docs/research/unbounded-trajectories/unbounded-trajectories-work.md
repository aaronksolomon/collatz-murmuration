# Unbounded Trajectories — Work Ledger

Date: 2026-07-07

Status: closed 2026-07-15; active successor is
[`unbounded-trajectories-work-02.md`](./unbounded-trajectories-work-02.md)

Purpose: preserve the chronological derivations, probe designs, computational
rounds, and interpretation changes of the unbounded-trajectory thread.

Current directions:
[`prefix-no-drop-ceiling-directions.md`](./prefix-no-drop-ceiling-directions.md).

Current results:
[`unbounded-trajectories-results.md`](./unbounded-trajectories-results.md).

## Seed Context

The useful object is not the raw endpoint ceiling

```math
F(w)=\frac{C_w}{2^n-3^u}.
```

Raw endpoint ceiling is vulnerable to a boundary artifact: words can front-load
zeros, cluster ones, and end in zero, producing a large endpoint value while
immediately violating the intended no-drop interpretation for a positive
window start.

The current object is therefore the effective no-drop ceiling

```math
F_{\mathrm{eff}}(w)=
\min_{\substack{1\le t\le |w|\\2^t>3^{u_t}}}
\frac{C_{w[:t]}}{2^t-3^{u_t}}.
```

For a least-start unbounded trajectory, any selected subcritical no-drop window
must satisfy $x_0\le F_{\mathrm{eff}}(w)$.  This creates the prefix/window
analogue of the cycle AB floor-loss signal:

```math
\Delta_{\mathrm{eff}}(w)
=F_{\mathrm{eff}}(w_{\mathrm{AB}})-F_{\mathrm{eff}}(w).
```

The first computational read is coherent:

- exhaustive small ending-zero rows through `(21,13)` show the effective
  synthetic maximizer matching an AB rotation;
- sampled $10^{15}$ trajectory windows usually fall below the AB effective
  ceiling;
- the repeated `(27,17)` trajectory window has stable relative loss
  `loss / AB = 0.38927767213505737` at Hamming distance `8`;
- the longer `(149,94)` trajectory window has relative loss
  `loss / AB = 0.87933365645814277` at Hamming distance `56`.

### Proof Fork

The emerging proof structure is a loss/rigidity dichotomy.

**Prefix AB Loss Dichotomy.**  For a least-start unbounded trajectory, either:

1. **Loss branch.**  There are infinitely many effective windows with
   AB-relative loss bounded below:

   ```math
   F_{\mathrm{eff}}(w)\le (1-\eta)F_{\mathrm{eff}}(w_{\mathrm{AB}}).
   ```

   Then cumulative loss across excursions forces return below $x_0$.

2. **Rigidity branch.**  Every large effective window is AB-near-extremal.
   Then the infinite parity word is locally mechanical / Sturmian over
   arbitrarily large scales.  The nested parity cylinders
   $x_0\equiv r_{w_n}\pmod{2^n}$ become pinned, forcing contradiction or
   eventual cycle-like closure.

This is the direct unbounded analogue of the cycle proof split:

| Cycle program | Unbounded program |
|---|---|
| AB floor loss appears | prefix AB effective loss appears repeatedly |
| integer pinning closes extremal case | nested AB pinning traps near-extremal infinite word |
| cycle exclusion handles closure | cycle half excludes periodic/cycle-like terminal case |

### Minimal Handoff Target

The best-case theorem is a finite forcing statement that converts the
unbounded problem back into the cycle problem as quickly as possible.

**U-Handoff - AB Rigidity Forces Cycle Closure.**  There should exist an
explicit rigidity scale such that a least-start trajectory satisfying

1. no return below its least start;
2. no cumulative effective AB loss strong enough to force descent;
3. effective windows that are AB-rigid at the required scale;

must contain two aligned windows whose parity-cylinder data force the same
accelerated state/phase.  Once this repeat or cycle-like closure is forced,
the existing cycle machinery should take over.

In schematic form:

```math
\text{no descent}+\text{loss avoidance}
\Longrightarrow
\text{AB-rigid nested residues}
\Longrightarrow
x_i=x_j \text{ in accelerated state/phase}
\Longrightarrow
\text{cycle case}.
```

The theorem should be attacked in a finite form:

```math
\forall \eta,K\ \exists N(\eta,K)
```

such that if every selected effective window up to scale $N$ avoids loss
$\ge\eta$ while satisfying the AB-rigidity certificate at tolerance $K$, then
two windows have compatible nested residues strong enough to imply closure.

The intended rigidity certificate should include:

- $R_{\mathrm{eff}}(w)$ close to `1`;
- nearest AB phase/shift;
- endpoint/phase loss inside the AB rotation class;
- limiting-prefix location and row;
- the parity-cylinder residue
  $x_{\mathrm{start}}\equiv r_w\pmod{2^{|w|}}$;
- compatibility of this residue with earlier/later certified windows.

This is the minimal theorem that would justify saying "cycle work takes over
from here."  It avoids proving a full global classification of unbounded
trajectories: only the loss-avoiding survivor must be forced into cycle-like
closure.

#### Fast-Falsification Plan For U-Handoff

The next probes should try to break U-Handoff before strengthening it.

Failure modes to search for:

- **Long loss avoidance without rigidity:** trajectories that avoid mild
  AB loss for long but whose selected windows are not AB/mechanical by any
  stable phase/distance metric.
- **Rigidity without residue pinning:** near-AB windows occur repeatedly, but
  their parity-cylinder residues remain mutually compatible without becoming
  overdetermined or periodic.
- **Phase escape:** windows are AB rotations, or very near them, but the
  selected phase drifts in a way that prevents closure.
- **Limiter escape:** near-AB full windows have limiting prefixes that jump
  around enough to defeat a clean nesting argument.
- **False closure signal:** residue compatibility appears at shallow modulus
  but disappears at larger modulus.

Minimal falsification observable:

```math
(\text{AB phase},\ \text{limiter phase},\
x_{\mathrm{start}}\bmod 2^n,\ R_{\mathrm{eff}},\ d_{\mathrm{AB}})
```

for every low-loss or near-AB effective window.  If many such windows can avoid
both descent and residue/phase repetition, U-Handoff needs revision.  If they
quickly pin or phase-lock, this becomes the main theorem target.

### Initial Lemma Stack

#### U-L1 - Effective Prefix AB Extremality

Fix a subcritical row $(n,u)$ with $2^n>3^u$, and restrict to windows ending in
`0`.  Among legal parity words in this row, the effective no-drop ceiling
$F_{\mathrm{eff}}(w)$ is maximized by an AB/mechanical word, up to explicit
endpoint rotation.

Stronger form:

```math
F_{\mathrm{eff}}(w_{\mathrm{AB}})-F_{\mathrm{eff}}(w)
\ge \operatorname{Loss}(n,u,d_H),
```

where $d_H$ is Hamming distance from the nearest AB rotation and
$\operatorname{Loss}(n,u,d)>0$ for $d>0$.

Status: data-supported for the current exhaustive small-row panel; needs
larger exhaustive rows, beam search, and a proof-facing boundary convention.

#### U-L2 - Effective Window Existence

Every least-start unbounded trajectory contains infinitely many subcritical
effective windows ending in `0`.

This is the selection theorem that the cycle setting did not need, because a
cycle already supplies a global subcritical row.

Status: open.

#### U-L3 - Loss/Rigidity Dichotomy

For the effective windows supplied by U-L2, either positive AB loss accumulates
infinitely often, or the trajectory is AB-rigid over arbitrarily long scales.

This should be targeted before trying to prove that a single fatal loss window
must occur.

Status: open; current probes support the loss branch quantitatively.

#### U-L4 - AB-Rigid Integer Pinning

An AB-rigid infinite parity word cannot be the parity word of a least-start
unbounded Collatz trajectory unless it becomes eventually periodic/cycle-like.

Mechanism: near-AB windows over many scales constrain the nested residue
classes

```math
x_0\equiv r_{w_n}\pmod{2^n}.
```

The intended conclusion is that avoiding AB loss forces nested AB pinning,
which is incompatible with a freely unbounded integer trajectory.

Status: open; next arithmetic branch to instrument.

#### U-L5 - Cycle Half Exclusion

If the rigidity branch produces eventual periodicity or cycle-like closure, the
cycle proof machinery should exclude the terminal case.

Status: depends on the final form of the cycle proof and on U-L4's closure
output.

### Initial Probe Queue

#### Probe A - Avoidance Probe

For many seeds, scan all effective windows and ask how long the trajectory can
avoid AB-relative loss above thresholds such as

```math
0.05,\quad 0.10,\quad 0.25,\quad 0.50.
```

Report the longest avoidance length, first lossy window, row $(n,u)$, Hamming
distance from AB, loss/AB, and endpoint parity.

Purpose: test whether lossy windows are unavoidable in ordinary trajectories.

Status: first fast-fail panel completed on 2026-07-07.  See
`working_data/unbounded_trajectories/prefix_ab_loss_avoidance_1e15_fastfail_20260707.md`.
Five starts above $10^{15}$ all crossed the $0.05$, $0.10$, $0.25$, and
$0.50$ loss thresholds.  Four crossed every threshold by accelerated stop
`32`; the remaining seed crossed every threshold at stop `211`.

#### Probe B - Near-AB Rigidity Probe

Filter effective windows with small Hamming distance from AB:

```math
d_H(w,w_{\mathrm{AB}})\le k.
```

Compute their parity-cylinder residue classes
$x_0\equiv r_w\pmod{2^n}$ and test whether near-AB windows have compatible
nested residues or rapidly become mutually incompatible.

Purpose: test the arithmetic rigidity branch.

#### Probe C - Cumulative Loss Probe

Choose a canonical sequence of effective windows, for example:

- first effective window after each new record;
- minimal no-drop ceiling window in each excursion;
- best subcritical suffix ending in `0`.

Compute cumulative log loss:

```math
\sum_k -\log\left(
\frac{F_{\mathrm{eff}}(w_k)}
{F_{\mathrm{eff}}(w_{\mathrm{AB},k})}
\right).
```

Purpose: test whether the loss branch compounds toward a descent theorem.

#### Probe D - AB Extremality Verification

For each row $(n,u)$, compare

```math
\max_w F_{\mathrm{eff}}(w)
```

against $F_{\mathrm{eff}}(w_{\mathrm{AB}})$.

Use exhaustive search for small rows and beam search for larger rows.

Purpose: support U-L1 and identify any endpoint/boundary correction term.

### Initial Compute And Target Sharpening

#### Central Normalized Observable

The next analytics layer should center on

```math
R_{\mathrm{eff}}(w)=
\frac{F_{\mathrm{eff}}(w)}
{F_{\mathrm{eff}}(w_{\mathrm{AB}})}.
```

For cumulative arguments, use

```math
L_{\log}(w)=-\log R_{\mathrm{eff}}(w)
```

rather than only raw ceiling difference.  Logs add naturally across selected
excursions, so this coordinate is better aligned with a cumulative descent
theorem.

Current examples:

| row | `R_eff` | `-log R_eff` |
|---:|---:|---:|
| `(27,17)` repeated window | `0.61072232786494263` | about `0.493` |
| `(149,94)` long window | `0.12066634354185729` | about `2.114` |

#### Avoidance Survival Curves

For each trajectory seed, scan effective windows and record the first crossing
of thresholds such as

```math
R_{\mathrm{eff}}\le 0.95,\quad
0.90,\quad
0.75,\quad
0.50,\quad
0.25.
```

Aggregate by seed scale, step horizon, row size, and density.  This gives an
empirical version of "loss is unavoidable" and should become the main evidence
surface for U-L2/U-L3.

#### Row-Normalized Loss Atlas

For each encountered row $(n,u)$, track:

- density $u/n$;
- AB effective ceiling;
- best trajectory $R_{\mathrm{eff}}$;
- minimum Hamming distance to AB;
- nearest AB phase/shift;
- raw endpoint ratio versus effective ratio;
- limiting-prefix length and row;
- endpoint parity / ending-zero context.

This separates AB-exact windows, near-AB lossy windows, and far-from-AB lossy
windows.

#### Structured Distance Beyond Hamming

Hamming distance is only a first coordinate.  The unbounded loss atlas should
add AB-local features already natural in the cycle/IAP work:

- weighted AB displacement;
- longest one-run and zero-run;
- AB block/gap validity;
- local factor context around mismatches;
- first limiting-prefix position;
- prefix density drift;
- limiting-prefix $R_{\mathrm{eff}}$ against its own AB reference.

The key analytics question is whether $R_{\mathrm{eff}}$ is predicted by
structured AB displacement better than by raw Hamming distance.

#### Limiting-Prefix Diagnostics

The prefix that realizes $F_{\mathrm{eff}}$ is the damage witness.  Record:

- `limiting_prefix_length / window_length`;
- `limiting_prefix_odd_steps / limiting_prefix_length`;
- whether the full window is the limiter;
- limiting-prefix row and AB-relative loss.

If most lossy windows have early limiters, the theorem shape is local-prefix
damage.  If full-window limiters dominate, the theorem shape is closer to
row-scale AB extremality.

#### Trajectory Versus Null Models

For each trajectory row, compare the observed window against:

- AB rotation;
- random same-row ending-zero words;
- exhaustive row maximum where feasible;
- beam-search row maximum for larger rows;
- near-AB shell samples.

This distinguishes random loss, AB-near loss, and possible integer-supplied
subcone behavior.

#### Residue Pinning Table

For near-AB windows, record parity-cylinder residues:

```math
x_{\mathrm{start}}\equiv r_w\pmod{2^n},
```

plus nearest-AB residue, agreement bits, and nesting compatibility with earlier
or later near-AB windows.  This directly instruments the rigidity branch.

#### Next Tool Target

Build `tools/probe_prefix_ab_loss_atlas.py`.

Expected outputs:

- `*_windows.csv`: selected effective windows with $R_{\mathrm{eff}}$,
  log loss, AB distance, limiter diagnostics, and structural features;
- `*_avoidance.csv`: first crossing of each $R_{\mathrm{eff}}$ threshold per
  seed;
- `*_row_atlas.csv`: row-level aggregates and null-model comparisons;
- `*_summary.md`: survival table plus top lossy and near-AB windows.

This would move the unbounded program from interesting examples to an empirical
theorem map.

### Initial Working Read

The right near-term theorem target is not "one fatal descent window."  It is:

> Either effective AB loss happens infinitely often, or the parity word is
> AB-rigid over arbitrarily long scales.

This separates the program into two tractable branches:

- **loss branch:** cumulative effective loss forces return below the least
  start;
- **rigidity branch:** AB-rigid nested residues force contradiction or
  cycle-like closure.

The current probes make the loss coordinate meaningful.  The next decisive
evidence is whether avoiding such loss causes parity windows to collapse
toward AB/gap-word rigidity.

## Entry 1 — AB Extremality Falsifier - 2026-07-07

`tools/probe_prefix_ab_extremality_falsifier.py` ran through rows up to
`n <= 32` with a `1,000,000` ending-zero combination cap.

- rows considered: `349`;
- rows exhaustively tested under the cap: `43`;
- strict non-AB winners: `0`;
- every tested row had `best / AB = 1`.

Read: the first direct attack on U-L1 did not find a counterexample.  This is
not yet structural, because many dense larger rows were skipped by the cap, but
it makes the next U-L1 task a structure/normal-form search rather than a simple
counterexample hunt.

## Entry 2 — AB Loss Avoidance Fast-Fail - 2026-07-07

`tools/probe_prefix_ab_loss_avoidance.py` tested the next adversarial question:
can large-start trajectories avoid mild effective AB loss for long?

Run:

```bash
screen -dmS prefix_ab_avoid_fast /bin/zsh working_data/run_prefix_ab_loss_avoidance_1e15_fastfail_20260707.zsh
```

Outputs:

- `working_data/unbounded_trajectories/prefix_ab_loss_avoidance_1e15_fastfail_20260707.csv`;
- `working_data/unbounded_trajectories/prefix_ab_loss_avoidance_1e15_fastfail_20260707.md`;
- `working_data/unbounded_trajectories/prefix_ab_loss_avoidance_1e15_fastfail_20260707.stdout.log`;
- `working_data/unbounded_trajectories/prefix_ab_loss_avoidance_1e15_fastfail_20260707.stderr.log`.

First-crossing read:

| seed | first $0.50$ loss crossing | row | $R_{\mathrm{eff}}$ | loss / AB | Hamming |
|---:|---:|---:|---:|---:|---:|
| `1000000000000027` | `[0,32)` | `(32,19)` | `0.38221359257652582` | `0.61778640742347424` | `8` |
| `1000000000000123` | `[0,12)` | `(12,7)` | `0.44432437953967552` | `0.55567562046032448` | `4` |
| `1234567891011123` | `[0,12)` | `(12,7)` | `0.11500111738357349` | `0.88499888261642656` | `4` |
| `3141592653589793` | `[0,7)` | `(7,4)` | `0.46534653465346537` | `0.53465346534653468` | `0` |
| `9007199254740991` | `[0,211)` | `(211,133)` | `0.033663633218774754` | `0.96633636678122525` | `80` |

Read: this probe did not expose long avoidance.  It strengthened the loss
branch by showing early, large $R_{\mathrm{eff}}$ collapse on all tested
large-start seeds.  The `3141592653589793` row is especially useful: Hamming
distance `0` but substantial loss means endpoint/phase selection matters even
inside the AB rotation class.  So the next analytics layer should distinguish
true non-AB displacement from AB phase loss.

## Entry 3 — Ledger Discipline Note - 2026-07-07

Historical-preservation mode from this point forward: append new research
state at EOF rather than rewriting earlier ledger entries.  Earlier edits in
this file were organized by topic; future updates should preserve chronology
unless the user explicitly asks for consolidation.

## Entry 4 — Handoff Falsifier Smoke - 2026-07-07

Built `tools/probe_prefix_ab_handoff_falsifier.py` to test the minimal
handoff theorem adversarially.  The probe selects effective windows that are
either low-loss or near an AB rotation and records:

```math
(\text{AB phase},\ \text{limiter phase},\
x_{\mathrm{start}}\bmod 2^n,\ R_{\mathrm{eff}},\ d_{\mathrm{AB}}).
```

Official smoke run:

```bash
screen -dmS prefix_ab_handoff_smoke /bin/zsh working_data/run_prefix_ab_handoff_falsifier_smoke_20260707.zsh
```

Outputs:

- `working_data/unbounded_trajectories/prefix_ab_handoff_falsifier_smoke_screen_20260707_windows.csv`;
- `working_data/unbounded_trajectories/prefix_ab_handoff_falsifier_smoke_screen_20260707_pairs.csv`;
- `working_data/unbounded_trajectories/prefix_ab_handoff_falsifier_smoke_screen_20260707.md`;
- `working_data/unbounded_trajectories/prefix_ab_handoff_falsifier_smoke_screen_20260707.stdout.log`;
- `working_data/unbounded_trajectories/prefix_ab_handoff_falsifier_smoke_screen_20260707.stderr.log`.

Parameters:

- seeds: `1000000000000027`, `1000000000000123`, `3141592653589793`;
- steps: `256`;
- maximum window length: `96`;
- low-loss cutoff: $R_{\mathrm{eff}}\ge 0.90$;
- near-AB cutoff: Hamming distance `<= 2`;
- selected record cap: `200` per seed.

Counts:

| seed | windows | comparable | selected | low-loss | near-AB | repeated keys | max residue agreement bits |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `1000000000000027` | `9426` | `3454` | `200` | `104` | `327` | `61` | `9` |
| `1000000000000123` | `10160` | `4231` | `200` | `166` | `387` | `74` | `9` |
| `3141592653589793` | `9748` | `3887` | `200` | `150` | `361` | `88` | `8` |

Pair read:

- selected windows: `600`;
- adjacent repeated certificate-key pairs: `223`;
- residue agreement counts: mostly `2` and `4` low bits, with maxima `8`
  or `9` bits;
- repeated actual start values: `0`.

Interpretation: the smoke run does not immediately falsify U-Handoff, because
phase/key recurrence is common among selected near-AB or low-loss windows.  It
also does not yet show closure; residue agreement is shallow at this scale and
no actual state repeats occur.  Next probe choices:

- increase horizon/window length to see whether residue agreement grows;
- tighten the certificate to exclude short-row noise;
- split AB-exact phase loss from genuinely non-AB displacement;
- compare repeated-key residue agreement against a trajectory-shuffled or
  same-row random baseline.

## Entry 5 — AB Envelope Framing - 2026-07-07

Important correction to the handoff interpretation: AB should not be treated
as an expected integer trajectory shape.  In the cycle program, real integer
paths do not realize anything remotely AB-like for long; they fail fast.  The
proof use of AB is comparative, not constructive.

The better unbounded framing is:

```math
\text{AB is the compressed comparison envelope, not the path.}
```

In the cycle setting, AB appears because it is minimax on $\rho$.  Geometrically,
it compresses the obstruction profile: the best possible ordering brings the
relevant minima and maxima closest together.  Non-AB orderings pay spread,
Green, or floor loss.  Then the $\log_2 3$ row condition prevents indefinite
climbing through favorable phases; failure to close eventually produces drop.

For unbounded effective windows, the analogue should therefore not be:

```math
\text{trajectory becomes AB-like}.
```

It should be:

```math
\text{trajectory windows are bounded by an AB-compressed envelope}.
```

If a least-start trajectory avoids effective AB loss for arbitrarily long, it
must repeatedly choose near-optimal phases of that envelope.  The forcing
question is whether those favorable phases can remain coherent indefinitely.
The expected dichotomy becomes:

```math
\text{repeated near-envelope windows}
\Longrightarrow
\begin{cases}
\text{phase/resource exhaustion forces drop},\\
\text{or exact phase recurrence creates cycle-like closure}.
\end{cases}
```

This changes the data target.  Hamming-to-AB and raw cylinder residue are too
literal by themselves.  The next useful observables should describe the
comparison envelope and the cost of failing to match its compressed profile:

- **profile width:** spread of the effective prefix/no-drop profile versus the
  best AB rotation profile;
- **limiter position:** where the effective ceiling breaks, especially whether
  loss is early-prefix, full-window, or AB-phase loss;
- **AB rotation envelope:** best rotation, second-best rotations, and the
  gap between favorable and unfavorable phases in the same row;
- **phase budget:** the sequence of required best AB shifts along a trajectory;
- **compression defect:** a profile-width or Green/rho defect, not just Hamming
  distance;
- **climb/drop accounting:** actual start/end ratio compared against the AB
  envelope and subsequent compensating drops.

Revised handoff target:

> If a least-start unbounded trajectory avoids effective AB loss for arbitrarily
> long, then its windows must repeatedly choose near-optimal AB envelope phases.
> The sequence of required phases either becomes algebraically incompatible
> with integer residues, exhausts favorable rotations and forces a drop, or
> repeats exactly enough for the cycle machinery to take over.

This is closer to the original cycle mechanism: AB supplies the extremal
compressed envelope; integer trajectories fail by being unable to live on that
envelope indefinitely.

## Entry 6 — Active-Limiter Compression Defect - 2026-07-07

GPT-5.5 theory note sharpened the algebraic object.  The right comparison is
not Hamming distance, raw AB closeness, or raw residue agreement.  It is the
prefix profile evaluated at the **active limiter times of the best AB
envelope**.

Fix a subcritical row $(n,u)$ and restrict to ending-zero words.  For a word
$w$, define prefix counts and denominators:

```math
u_t(w)=\#\{i<t:w_i=1\},\qquad
D_t(w)=2^t-3^{u_t(w)}.
```

For subcritical prefixes $D_t(w)>0$, define the prefix no-drop profile

```math
P_t(w)=\frac{C_{w[:t]}}{D_t(w)}.
```

The effective ceiling is

```math
F_{\mathrm{eff}}(w)=\min_{t\in\mathcal S(w)}P_t(w),
```

where $\mathcal S(w)$ is the effective subcritical prefix set used by the
probe.  In current code, `effective_no_drop_ceiling` uses all positive
denominator internal prefixes; selected trajectory windows are ending-zero.

For the row, compute all ending-zero AB rotations $a_\theta$ and choose the
best AB envelope

```math
\theta_* \in \arg\max_\theta F_{\mathrm{eff}}(a_\theta),
\qquad
F_{\mathrm{AB}}=F_{\mathrm{eff}}(a_{\theta_*}).
```

The AB active limiter set is

```math
\mathcal L_{\mathrm{AB}}
=\{t\in\mathcal S(a_{\theta_*}):P_t(a_{\theta_*})=F_{\mathrm{AB}}\}.
```

For any probability weight $\lambda$ supported on
$\mathcal L_{\mathrm{AB}}$, define the active-limiter compression defect

```math
\mathcal D_\lambda(w)
=
F_{\mathrm{AB}}
-
\sum_{t\in\mathcal L_{\mathrm{AB}}}\lambda_tP_t(w).
```

Then formally

```math
F_{\mathrm{AB}}-F_{\mathrm{eff}}(w)
\ge
\mathcal D_\lambda(w),
```

because $F_{\mathrm{eff}}(w)\le \sum_t\lambda_tP_t(w)$ and
$P_t(a_{\theta_*})=F_{\mathrm{AB}}$ on the AB active set.

The canonical computable version is the simplex extreme point:

```math
\mathcal D_{\mathrm{act}}(w)
=
F_{\mathrm{AB}}
-
\min_{t\in\mathcal L_{\mathrm{AB}}}P_t(w).
```

This gives a formal lower bound:

```math
F_{\mathrm{AB}}-F_{\mathrm{eff}}(w)
\ge
\mathcal D_{\mathrm{act}}(w).
```

The note's strongest new idea is that the actual loss decomposes exactly into
two nonnegative terms, assuming AB is row-extremal:

```math
F_{\mathrm{AB}}-F_{\mathrm{eff}}(w)
=
\mathcal D_{\mathrm{act}}(w)
+
\mathcal M_{\mathrm{lim}}(w),
```

where

```math
\mathcal M_{\mathrm{lim}}(w)
=
\min_{t\in\mathcal L_{\mathrm{AB}}}P_t(w)
-
\min_{t\in\mathcal S(w)}P_t(w).
```

Interpretation:

- $\mathcal D_{\mathrm{act}}$ is compression defect: failure to match the AB
  envelope at the AB active limiter prefixes.
- $\mathcal M_{\mathrm{lim}}$ is limiter migration defect: the actual word has
  an even worse active limiter away from the AB active set.

This explains the earlier AB-exact but lossy case: a word can match an AB
rotation in Hamming distance but still pay phase or limiter migration loss.

Log version for cumulative work:

```math
\mathcal E_{\mathrm{act}}(w)
=
\log F_{\mathrm{AB}}
-
\min_{t\in\mathcal L_{\mathrm{AB}}}\log P_t(w),
```

so

```math
\log\frac{F_{\mathrm{AB}}}{F_{\mathrm{eff}}(w)}
\ge
\mathcal E_{\mathrm{act}}(w).
```

Green-kernel bridge: on the AB active set,

```math
\mathcal D_\lambda(w)
=
\sum_{t\in\mathcal L_{\mathrm{AB}}}\lambda_t
\left[
P_t(a_{\theta_*})-P_t(w)
\right].
```

If $u_t(w)=u_t(a_{\theta_*})$ on active limiter times, denominators match and
the defect becomes linear:

```math
\mathcal D_\lambda(w)
=
\left\langle G_\lambda,\ a_{\theta_*}-w\right\rangle,
```

where

```math
G_\lambda
=
\sum_{t\in\mathcal L_{\mathrm{AB}}}
\frac{\lambda_t}{D_t}G_t.
```

This is the prefix analogue of the cyclic Green kernel: a weighted
half-line/prefix response concentrated at the AB limiter times.

The majorization coordinate should be prefix-count/transport based, not
Hamming based.  Let $p_j(w)$ be the position of the $j$-th one.  A structural
defect should look like

```math
\mathcal T_\lambda(w)
=
\sum_{j=1}^u
\kappa_j |p_j(w)-p_j(a_{\theta_*})|,
```

with weights $\kappa_j$ derived from the active Green kernel.  This measures
how far the one-mass moves away from the compressed AB envelope in directions
that matter to active prefix ceilings.

For overlapping or nested windows, the best AB phase need not be constant.
For $W_k=w[i_k:j_k]$, row $(n_k,u_k)$, and best AB phase $\theta_k^*$, define
the global phase cocycle

```math
\Theta_k=\theta_k^*-i_k\pmod{n_k}.
```

For nested windows, compare phases through an exact or approximate restriction
map:

```math
H_{k+1\to k}
=
\operatorname{dist}
\left(
\theta_k^*,\pi_{k+1\to k}(\theta_{k+1}^*)
\right).
```

Revised dichotomy:

- positive phase handoff defect occurs often, producing compression loss;
- or phase handoff becomes coherent, forcing nested AB-envelope rigidity and
  integer-shadow pinning.

### Follow-On Target: Active-Limiter Compression Defect

Build a diagnostic that, for each selected effective window $w$:

1. computes $F_{\mathrm{eff}}(w)$;
2. computes all ending-zero AB rotations for the same row;
3. finds $\theta_*$ and $F_{\mathrm{AB}}$;
4. computes $\mathcal L_{\mathrm{AB}}$;
5. computes $\mathcal D_{\mathrm{act}}(w)$;
6. computes log defect $\mathcal E_{\mathrm{act}}(w)$;
7. computes migration defect $\mathcal M_{\mathrm{lim}}(w)$;
8. records the phase cocycle coordinate $\Theta_k$.

Key columns:

- `actual_loss`;
- `active_defect`;
- `migration_defect`;
- `active_explained_fraction = active_defect / actual_loss`;
- `migration_fraction = migration_defect / actual_loss`;
- `ab_active_limiter_times`;
- `actual_limiter_time`;
- `limiter_overlap`;
- `best_ab_phase`;
- `global_phase_cocycle`;
- `phase_gap`;
- `nearest_ab_hamming`;
- `green_transport_defect`.

Interpretation:

- If `active_defect` explains most observed loss, active-limiter compression
  is the right theorem object.
- If `active_defect` is often small while actual loss is large, limiter
  migration is essential and the theorem needs both terms.
- If phase cocycles are incoherent across overlaps, phase handoff defect may be
  the route to forced loss.
- If phase cocycles cohere, that is the route to AB-envelope rigidity and
  eventual cycle handoff.

## Entry 7 — Active-Limiter Probe Suite Note - 2026-07-07

Built `tools/probe_prefix_ab_active_limiter_defect.py` as the first streaming
probe in the active-limiter suite.  It computes, for selected trajectory
windows:

- actual effective AB loss;
- active-limiter compression defect;
- limiter migration defect;
- log loss and active log defect;
- AB active limiter times;
- actual limiter time and overlap;
- best AB phase, nearest AB phase, phase gap, and global phase cocycle;
- prefix width and transport defect.

The exact split

```math
F_{\mathrm{AB}}-F_{\mathrm{eff}}(w)
=
\mathcal D_{\mathrm{act}}(w)+\mathcal M_{\mathrm{lim}}(w)
```

is computationally useful, but smoke data raised a warning: short-row and
boundary effects can dominate the active/migration read.  Do not treat an
unstratified migration-dominance result as theorem evidence.  The next real
run should be length-stratified and should report candidate density by band in
the working-data summary, not in this ledger.

Planning consequence for the probe suite:

1. keep the active/migration decomposition as the primary accounting identity;
2. add a stricter shared-domain variant where AB active times must be
   subcritical and comparable for the observed word;
3. add a limiter-migration atlas that treats actual limiter movement as the
   main object;
4. add a phase-handoff probe over nested/overlapping windows to decide whether
   migration is driven by incoherent best-envelope phases;
5. add same-row random or shuffled baselines to see whether the observed
   migration dominance is trajectory-specific.

## Entry 8 — IA Reorientation And Document Handoff - 2026-07-15

The current IA program is an obstruction-first cycle program, not a completed
cycle-exclusion theorem and not a direct proof layer for unbounded trajectories.
The reusable interfaces here are limited to exact affine word arithmetic,
parity-cylinder residues, comparison-envelope ideas, and Green-response
methods.  Canonical AB-rooted loss, cycle rotation invariance, and sparse legal
bridge nonattainment remain cycle-specific unless a new theorem imports a
finite excursion window into their scope.

The terminal handoff target U-L5 is therefore corrected as follows: if the
unbounded rigidity branch produces exact state/phase recurrence, it produces a
cycle candidate.  Discharge of that candidate depends on whatever cycle-
exclusion theorem is established at that time; current IA work does not yet
provide universal closure.

Document roles from this entry forward:

- `unbounded-trajectories-results.md` governs exact identities, bounded
  computations, falsified claims, and claim status;
- `prefix-no-drop-ceiling-directions.md` governs current priorities and
  interfaces;
- this file remains the append-only chronological work ledger;
- factual probe outputs remain under `working_data/unbounded_trajectories/`.

The results extraction also corrects the active-limiter sign language.  The
accounting identity is exact on the shared prefix domain, and limiter migration
is nonnegative, but the active compression term can be negative without an
additional inequality.  The July calibration exhibits that behavior.

## Entry 9 — Ledger Closure And Successor Handoff - 2026-07-15

This first ledger volume is complete.  It preserves the initial program seed,
the July 7 probe rounds, the AB-envelope correction, the active-limiter
accounting work, and the IA reorientation.  New work continues in
[`unbounded-trajectories-work-02.md`](./unbounded-trajectories-work-02.md),
whose compact seed imports the current results and directions without repeating
this history.
