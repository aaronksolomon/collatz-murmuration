# G_A^- Ordering on A/B Gap Vectors

**Date:** 2026-06-22

## Setup

Fix a positive-denominator row $(n,u)$ with $v = n-u$, $D = 2^n - 3^u > 0$, and
A/B block counts $a = 2v - u \geq 0$, $b = u - v \geq 2$.

Encode an A/B necklace by its cyclic gap vector

```math
\boldsymbol\gamma = (\gamma_0, \ldots, \gamma_{b-1}), \quad \gamma_j \geq 0, \quad \sum_j \gamma_j = a,
```

where $\gamma_j$ is the count of A blocks after the $j$-th B block in the trough-rooted word
$B\, A^{\gamma_0}\, B\, A^{\gamma_1} \cdots B\, A^{\gamma_{b-1}}$.

The key statistic is the **minimum cycle coordinate**

```math
x_{\min}(\boldsymbol\gamma) = \min_k x_k = \min_k \frac{\rho_k}{D},
```

computed over all bit positions $k$ via `cycle_coordinate_vector`.
The AB minimax theorem (Proposition 6) says $x_{\min}$ is maximized by the upper
mechanical gap vector

```math
\gamma^\uparrow_j = \left\lceil \frac{(b-j)a}{b} \right\rceil
             - \left\lceil \frac{(b-j-1)a}{b} \right\rceil.
```

The **G_A^- move** at source $s$ (valid when $\gamma_s > 0$) produces

```math
\boldsymbol\gamma' = \boldsymbol\gamma \text{ with } \gamma_s \mapsto \gamma_s - 1,\; \gamma_{s-1 \bmod b} \mapsto \gamma_{s-1 \bmod b} + 1.
```

## Empirical finding

**Probe:** `tools/probe_ga_minus_ordering.py`, data in `working_data/ga_minus_ordering.md`.

For all positive-denominator rows with $b \geq 2$ and $n \leq 30$ (462 gap vectors in the
largest case, zero failures):

> **Every gap vector strictly below the x_min maximum has at least one G_A^- move
> that strictly increases $x_{\min}$.**

The only gap vectors with no improving G_A^- move are the $b$ cyclic rotations of
$\gamma^\uparrow$ — all of which already achieve the maximum $x_{\min}$.

Equivalently: **G_A^- well-orders the gap necklace classes** (cyclic equivalence classes
of gap vectors) by $x_{\min}$, with $[\gamma^\uparrow]$ as the unique sink.

## Audit notes and cautions

The report tables mark some rows as `NO` because they test rooted gap vectors.
Those are not counterexamples to the necklace-class statement.  In rows with
$b\nmid a$, nontrivial rotations of $\gamma^\uparrow$ are distinct rooted vectors
with the same maximal $x_{\min}$, and they have no improving move because they
are already at the maximum.  A direct necklace-class check for all sampled rows
with $n\le30$ found:

```text
rows checked: 40
largest gap-vector set: 462
below-maximum stuck vectors: 0
top set differs from rotations of \gamma^up: 0
```

Two interpretation cautions:

1. The optimized statistic here is $x_{\min}=\min_k\rho_k/D$, not
   $G_A^-$ itself.  This is directly relevant to AB minimax / floor ordering,
   but it is only indirectly relevant to centered-defect statements unless
   paired with a profile-shape or lower-envelope comparison.
2. The phrase "the delta depends only on which gap it transfers from and to"
   should be treated carefully.  The exact delta also depends on the local
   gap sizes / active trough selected by the full vector.  What the small data
   actually show is weaker and still useful: despite some harmful moves, every
   non-maximal necklace has at least one improving predecessor transfer.

## Pattern in the deltas

Within a fixed row, the G_A^- delta at each move has the same sign structure across
all vectors at a given $x_{\min}$ level:

- At the bottom level (most imbalanced, e.\boldsymbol\gamma., all weight in one slot), every move is
  improving.
- At intermediate levels, at least one move improves while others may harm or be neutral.
- At the maximum ($\gamma^\uparrow$ and its rotations), all moves are non-improving (delta ≤ 0).

The magnitudes are exact fractions in $\mathbb{Z}[1/D]$.
Notably, the delta from a given move depends only on which gap it transfers from
and to — not on the full shape of the remaining gaps.

## The "NO" rows

Rows where G_A^- is *not* a well-ordering on individual vectors (as opposed to necklace
classes) are exactly those where $\gamma^\uparrow$ has distinct cyclic rotations, i.e.,
$b \nmid a$ (the A blocks do not divide evenly among B gaps). In these rows, all
non-$\gamma^\uparrow$ rotations of $\gamma^\uparrow$ are stuck only because they already
achieve the maximum — no word *below* the maximum is ever stuck.

Rows where G_A^- *is* a well-ordering on individual vectors: those with $b \mid a$,
e.\boldsymbol\gamma., $(n,u) = (10,6), (14,8), (15,9), (18,10), (20,12)$, where $\gamma^\uparrow = (a/b, \ldots, a/b)$
is rotationally symmetric.

## Relationship to the local ladder conjecture

The local ladder conjecture concerns fine-grained unit transfers in the full $u$-entry
gap vector (one zero moved one position). G_A^- operates at the coarser B-block level:
one A block (a single zero in the parity word) moved between B-gap slots.

The two levels are related:

- Within the AB family, a single G_A^- move corresponds to a non-adjacent unit transfer
  in the fine-grained gap vector — it skips over intervening A-block positions.
- The local ladder conjecture (if proved) implies G_A^- well-ordering as a corollary,
  because any non-maximal AB word is non-balanced in the fine-grained sense and admits
  a fine-grained improving move. The data here confirms the B-block-level version
  directly, without needing the fine-grained machinery.

## Mechanics visible in the small data

**Symmetry of stuck rotations.** In row $(19,11)$ with $a=5, b=3$, the upper mechanical
$(1,2,2)$ has rotations $(2,1,2)$ and $(2,2,1)$, both at $x_{\min} = 826391/347141$.
Each rotation has exactly one zero-delta move (to another rotation) and two strictly
negative moves — no escape.

**Large negative moves coexist with improving ones.** Many vectors have both a large
negative delta and a large positive delta from different sources. The improving move
always exists regardless of the harm from other moves.

**Uniform deltas at the top.** At the maximum level (rotations of $\gamma^\uparrow$),
all G_A^- move deltas are equal in magnitude when $b \mid a$ — e.\boldsymbol\gamma., in $(20,12)$
with $\gamma^\uparrow = (1,1,1,1)$, every move gives delta $= -376848/517135$.

## Status

Empirically confirmed for all $n \leq 30$, $b \geq 2$.
No counterexample found. No proof attempted here.

The finding is consistent with (and slightly stronger than) what Proposition 6 of the
AB minimax proof requires: not just that $\gamma^\uparrow$ is the global maximum, but that
the maximum is reachable from any starting gap vector by a sequence of G_A^- steps,
each strictly improving $x_{\min}$ (up to necklace equivalence).

## Follow-up push

The possible connection to L1B high-suffix escape was sent to `tnh-gen` as a
separate algebra review:

```text
session: ga_ordering_hse_tnh_20260622
input: working_data/tnh_gen_ga_ordering_hse_bridge_input_20260622.md
output: working_data/tnh_gen_ga_ordering_hse_bridge_gpt55_20260622.md
stdout: working_data/tnh_gen_ga_ordering_hse_bridge_gpt55_20260622.stdout.log
stderr: working_data/tnh_gen_ga_ordering_hse_bridge_gpt55_20260622.stderr.log
status check: screen -ls
```
