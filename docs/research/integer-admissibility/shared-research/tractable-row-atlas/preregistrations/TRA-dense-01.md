# TRA Dense Cover 01

Date: 2026-09-08. Status: preregistered before fiber enumeration.
Authorization: user's intelligent continuation; local TRA-05/C2.

## Exact Domain

For every $r=0,\ldots,12$ and surplus $s\in\{0,1\}$, define locally

```math
H_r^-=(101)^r1001100,\quad H_r^+=(011)^r0100101,\quad
N=3r+7,\quad U=2r+3,\quad
\sigma=[\rho(H_r^-)]_{3^{U+s}},
```

and enumerate the complete arithmetic fiber

```math
\mathcal F_{r,s}=\{H\in\{0,1\}^N:|H|_1=U,
\ \rho(H)\equiv\sigma\pmod{3^{U+s}}\},\qquad
\rho(H)=\sum_{i:H_i=1}2^i3^{\#\{j>i:H_j=1\}}.
```

There is no additional prior, zero padding, terminal-integer constraint,
canonicality test or state-window filter. These are arithmetic fibers, not
actual surviving hard-row carriers.

Write $H\prec K$ when every ordered one-position of $H$ is at most the
corresponding position of $K$, with $H\ne K$. An excursion is a maximal
interval where the prefix-weight difference is strictly positive, between
successive returns to zero. For every retained $H\succ H_r^-$ record its
excursion count $m(H_r^-,H)$, and compute

```math
\mu_{r,s}=\min_{H\in\mathcal F_{r,s},\ H_r^-\prec H}m(H_r^-,H).
```

Retain the entire upper cone, not only $[H_r^-,H_r^+]$. The known upper
endpoint ensures a nonempty cone; an empty one is a failed control.

## Complete Sieve And Controls

Enumerate every integer $R$ in

```math
[3^U-2^U,\ 2^{N-U}(3^U-2^U)]\cap(\sigma+3^{U+s}\mathbb Z).
```

Decode the first $N$ parity bits of the formal nonnegative trajectory from
$x=[-3^{-U}R]_{2^N}$, allowing $T(0)=0$. Retain a decoded word only if
its weight is $U$ **and** its exact numerator is $R$. The parity-cylinder
bijection proves completeness; a weight match alone is insufficient.
The number of tested lifts is at most $\lceil2^{r+4}/3^s\rceil$ per case,
at most 174,748 across all 26 cases.

Replay the symbolic endpoint formulas

```math
\rho(H_r^-)=189\cdot9^r-140\cdot8^r,\quad
\rho(H_r^+)=270\cdot9^r-140\cdot8^r,\quad
\Delta\rho=3^{U+1}.
```

Both endpoints must occur. Their interval in the full fiber must contain
exactly those two endpoints; their excursion count is $r+2$. Compare the
sieve with exhaustive fixed-weight words only in small unit-test fixtures
$N\le7$, not as the production enumeration. Validate the formal-zero case.

## Forecast And Branches

The uncredited analytic inputs are a high-arity thin cover and a known
one-excursion escape at $r=0,s=0$. No whole-cone outcome is assumed. The
near-worst expectation is that cover arity overstates minimum escape arity;
it need not imply a uniform bound of two. This is a deterministic family
audit, not statistical evidence about random rows.

- $\mu_{r,s}\le2$ throughout: preserve all minimizing witnesses; C2T asks
  for a uniform explicit escape identity and its exact surplus dependence.
- Some $\mu_{r,s}>2$: preserve the complete smallest countercase and all
  alternative escapes; C2T asks for an analytic lower bound and separately
  whether padding/critical embedding/window survival preserves it.
- Varying small arity: preserve its exact dependence, with no inference
  that the prescribed cover controls the optimum.
- Empty cone or any identity mismatch: invalid control, preserve and repair.
- Cap: retain all lifts, accepted words and next numerator cursor. An
  unfinished best-so-far escape is an upper bound only.

Complete all 26 cases even after the first failure of a bound of two;
the finite family dependence is part of the declared question. No larger
panel, padding run or actual-row transfer is silently included.

## Operation

Tool `tools/probe_tra_dense.py`, wrapper `tools/run_tra_dense.zsh`;
deterministic, no seed or external data. Hash tool, preregistration and
imported helpers before evaluation. Exclusive output prefix `TRA-dense-01`
under `working_data/tractable-row-atlas/`. Stream every attempted lift to
CSV, retained fiber words to JSONL, complete case counts/minimizers to CSV,
events and atomic checkpoints at most 1.5 seconds apart. Each checkpoint
retains case and numerator cursor; preserve current best-so-far witness.
Cap 120 seconds, 128 MiB data, 3 GiB RSS.

Launch `screen -dmS tra-dense-01 /bin/zsh tools/run_tra_dense.zsh`.
Status `tail -n 3 working_data/tractable-row-atlas/TRA-dense-01.log`.
Use the shared `TRA-c01-01-summary.md`; consolidate with the connected
endpoint audit in this round's factual ledger entry.
