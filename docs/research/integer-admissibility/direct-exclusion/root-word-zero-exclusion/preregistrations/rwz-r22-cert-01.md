# RWZ R22 Exact Certificate 01 Preregistration

Date: 2026-08-19

Status: completed exact certificate; canonical detached run `02` eliminated
all thirteen targets

## Purpose

This round tests only the finite dyadic obligations left after the exact
Barina-independent real-envelope, lower-pin, and early-cap-aware modulo-$8$
reductions at

```math
\operatorname{edge}_3(F)=22.
```

It is not another uniform-depth scan. The implementation regenerates the
complete top-contact domain, proves that its analytic and finite dispositions
form an exact partition, and processes only the six unresolved cell-level
reachable sets and thirteen multiplier targets.

No verified-basin bound, state-size bound, or consequence of
$x_{\min}<2^{75}$ is imported.

## Exact 24-Case Partition

Write a case as
$(\ell,t_1,p_{t_1},a_1;\mu)$, where

```math
m=2^{\ell-2}3^{22}\mu,
\qquad \mu\text{ is positive and odd}.
```

The exact multiplier ceiling and top-contact predicates regenerate the
following eleven cells:

```math
\begin{array}{c|c}
(\ell,t_1,p_{t_1},a_1)&\mu\\ \hline
(2,2,0,1)&1,3,5,7,9,11,13,15,17\\
(3,3,0,1)&1,3,5,7\\
(4,4,0,1)&1,3\\
(4,4,0,2)&1,3\\
(5,4,1,2)&1\\
(5,5,0,1)&1\\
(5,5,0,2)&1\\
(6,5,1,2)&1\\
(6,6,0,1)&1\\
(6,6,0,2)&1\\
(6,6,0,3)&1.
\end{array}
```

The real cap envelope removes all four $\ell=6$ cells and the multiplier
subcases

```math
(4,4,0,1;3),
\quad
(2,2,0,1;13,15,17),
\quad
(3,3,0,1;7).
```

The lower real pin removes $(2,2,0,1;1)$. The exact early-cap-aware
modulo-$8$ certificate removes $(5,4,1,2;1)$: its reachable set is
$\{1,3,7\}$ while its target is $5$.

These eleven analytic cases and the thirteen finite cases below must be
disjoint and exhaust all twenty-four regenerated cases before any search
begins.

## Finite Obligation Matrix

For a cell and multiplier, the normalized target is

```math
\operatorname{tar}_{\mu,Q}
:=-\mu3^{22+t_1+1}\pmod{2^Q}.
```

The exact cell-level computations are

```math
\begin{array}{c|c|c}
(\ell,t_1,p_{t_1},a_1)&\mu&Q\\ \hline
(4,4,0,1)&1&12\\
(4,4,0,2)&1,3&12\\
(5,5,0,1)&1&12\\
(5,5,0,2)&1&12\\
(2,2,0,1)&3,5,7,9,11&16\\
(3,3,0,1)&1,3,5&20.
\end{array}
```

Thus only six reachable unions are computed. Multiple $\mu$ values in one
cell are target checks against the same union.

## Early-Cap-Aware State

For a fixed cell, depth, and cap schedule, let

```math
\operatorname{Reach}_{k,p}^{(Q)}\subseteq\mathbb Z/2^Q\mathbb Z
```

be the exact reachable residue set after phase $t=t_1+k$ with
$p_t=p$. The path starts at the exact top contact and obeys

```math
p_{t_1}=p_{t_1}^{\mathrm{cell}},
\qquad
p_t\le p_{t+1}\le U_{t+1},
\qquad
U_t=\left\lfloor\frac{zt}{u}\right\rfloor.
```

Schedules comprise:

1. one late branch representing every $t_2\ge t_1+Q$;
2. every
   ```math
   t_1<t_2<t_1+Q,
   \qquad
   a_1<a_2\le\left\lfloor\frac{zt_2-1}{u}\right\rfloor.
   ```

The late branch is exact, not heuristic. Since
$\ell=t_1+p_{t_1}$ and $p_t\ge p_{t_1}$, every term beginning at
$t\ge t_1+Q$ has residual valuation

```math
t+p_t-\ell
\ge (t_1+Q)+p_{t_1}-\ell
=Q.
```

It therefore vanishes modulo $2^Q$. All switches at or after $t_1+Q$ have
the same retained cap and path constraints as the single late branch.

For an early schedule, $p_t<a_2$ is mandatory from $t_2$ through the local
window. The active cap is $a_1$ before $t_2$ and $a_2$ afterward. One local
term is

```math
\tau_Q(t,p;c)
=\mathbf 1_{p<c}
2^{t+p-\ell}(2^{c-p}-1)3^{-(t-t_1)}
\pmod{2^Q}.
```

At the switch, paths remain separated by the exact `RWZ-R11` geometry:

```math
\begin{array}{c|c}
\text{overlap}&p_{t_2}<a_1\\
\text{seam}&p_{t_2-1}<a_1\le p_{t_2}\\
\text{genuine gap}&p_{t_2-1}\ge a_1.
\end{array}
```

No assumption that an early switch is overlap is permitted.

## Dual Exact Engines And Controls

Every schedule is evaluated twice:

1. a forward bitset dynamic program, retaining overlap/seam/gap tags;
2. an independently directed backward suffix-reachability program.

The complete residue bitsets must agree, not merely their target decisions.
The implementation additionally must:

- regenerate the eleven cells and twenty-four multipliers from the exact
  multiplier ceiling and top-contact inequalities;
- recompute the seven base cap-envelope margins by exact integer
  cross-multiplication, derive the two larger $\ell=2$ multiplier subcases by
  monotonicity, and refuse a hard-coded-only analytic partition;
- recompute the lower real-pin margin from the strict multiplier endpoint;
- emit the complete analytic/finite partition before computation;
- reproduce the early-cap-aware modulo-$8$ control
  $\{1,3,7\}\not\ni5$ by both dynamic engines and a third direct
  enumeration of every small path;
- assert algebraically that every switch with $t_2\ge t_1+Q$ first contributes
  at residual valuation at least $Q$, and cross-check the boundary schedule
  against the grouped late branch throughout the retained window;
- enumerate the late branch and every legal contributing early schedule;
- hash every completed cell union;
- reconstruct every retained target as an explicit monotone path;
- verify each witness in normalized coordinates, in direct
  modulo-$2^Q$ coordinates, and in the unnormalized collision modulo
  $2^{Q+\ell-2}$.

Any disagreement between engines or coordinate checks is a failed run, not a
mathematical outcome.

## Outcomes

The mutually exclusive outcomes are:

1. **all targets eliminated:** none of the thirteen targets lies in its exact
   reachable union;
2. **finite exclusion falsified:** one or more targets is reachable, with a
   reconstructible schedule, geometry, and path;
3. **stopped or failed:** only completed schedule rows are usable and no
   incomplete cell receives a decision.

An empty matrix may be considered for theorem-level promotion only after an
independent audit confirms the complete 24-case partition and both exact
engines. It would discharge the named $r=22$ obligation and, together with
`RWZ-R12`, support $\operatorname{edge}_3(F)\le21$. A retained target is only
a necessary prefix-relaxation witness, not a neutral filter, legal ideal, or
cycle.

## Durability And Outputs

Output prefix:
`working_data/root-word-zero-exclusion/RWZ-r22-cert-01`.

Required artifacts are:

- `*-partition.csv` — all twenty-four regenerated dispositions;
- `*-cells.csv` — six union decisions, counts, and hashes;
- `*-targets.csv` — thirteen exact target decisions;
- `*-schedules.csv` — every late or early schedule and dual-engine check;
- `*-witnesses.jsonl` — reconstructible retained targets, if any;
- `*-events.jsonl` — start, heartbeat, schedule, witness, signal, and terminal
  events;
- `*-checkpoint.json` — atomic current state and counters;
- `*-summary.md` — continuously refreshed operational manifest;
- `*.log` — combined detached stdout and stderr.

Rows are flushed and synchronized after every completed schedule. The
checkpoint and manifest are refreshed during inner layers and at least every
two seconds. `SIGHUP`, `SIGINT`, and `SIGTERM` are deferred to a durable DP
layer or completed-schedule boundary. Existing outputs are never overwritten.
The focused launch gate must include an actual deferred-`SIGTERM` test and
confirm a stopped checkpoint plus a durable signal-boundary event.

## Detached Launch

- session: `rwz_r22_cert_01`;
- runner: `tools/run_rwz_r22_cert.zsh`;
- implementation: `tools/probe_rwz_r22_cert.py`;
- focused tests: `tests/test_probe_rwz_r22_cert.py`;
- planned command:
  `screen -T xterm -dmS rwz_r22_cert_01 /bin/zsh tools/run_rwz_r22_cert.zsh`.

Implementation launch-gate verification: the focused test file passes with
nine tests, the targeted Ruff check and format check pass, and the runner
passes shell syntax validation. An independent audit verified the exact
partition, $371$ schedules, both engines, coordinate maps, and durability.
The full test suite was not run.

## Execution Record

The canonical execution used successor run label `02` because the initial
sandboxed `screen` process could not execute its child shell. Run `02` was
launched detached as

`screen -dmS rwz_r22_cert_02 /bin/zsh USER_HOME/Desktop/Projects/collatz/tools/run_rwz_r22_cert.zsh 02`.

It completed all $6$ cells, $371$ schedules, $371$ dual-engine checks, and
$13$ targets with no retained target or witness. The factual return is
[`RWZ-r22-cert-02.md`](../compute-returns/RWZ-r22-cert-02.md), and the
multi-run operational record is
[`RWZ-r22-cert-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-r22-cert-summary.md).
