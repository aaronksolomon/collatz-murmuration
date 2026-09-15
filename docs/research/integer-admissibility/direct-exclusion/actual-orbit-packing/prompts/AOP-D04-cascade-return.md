# AOP Direction-04 Adaptive Cascade Compute Return

Date: 2026-08-13

Status: completed finite probe outcome; supporting evidence only

## Compute statement

Gate A replayed the frozen `34,813`-record first-hit stream through the exact
solution lattice

```math
x_q=x_{\max}^{\mathrm{FH}}-q2^N,
\qquad
e_q=\operatorname{Lift}_K+qD_K,
```

with

```math
q_{\max}
=
\min\left\{
\left\lfloor\frac{x_{\max}^{\mathrm{FH}}-1}{2^N}\right\rfloor,
\left\lfloor
\frac{\mathcal B_{K;n,u}-\operatorname{Lift}_K}{D_K}
\right\rfloor
\right\}
```

on the proper branch, and checked `AOP-R28.6` exactly.

Gate B used the exact raw factor

```math
G_X(k)=1+\frac{1-(2/3)^k}{X}
```

on every coprime positive-determinant row with $8\le u\le250$ and
$u-z\ge2$. At each declared integer scale it compared the maximal-run
optimizer with the same-face runner-up and the balanced maximum on every
lower-rank face.

Gate C began with the `91` joint records at $(u,z,X)=(29,17,174)$ whose
certified upper margin lay within $10^{-3}$ of the best feasible source
margin. For radius two, a candidate in the adjacent cylinder at index $i$
was retained only if its exact excursion image lay in the adjacent cylinder
at $i+1$ and remained at least $X$. The outcome-triggered extension applied
the same gate to all `5,802` balanced connected joint transition matrices.
Every assignment used the first $z=17$ accepted candidates at each state,
an exact rational selected product, and a directed matching upper guard.

## Exact statistics

### First-hit lattice replay

- Records: `34,813`.
- Integral $x_{\max}^{\mathrm{FH}}$: `34,813`; failures: `0`.
- Exact budget identities: `34,813`; failures: `0`.
- $x_{\max}^{\mathrm{FH}}>0$: `0`.
- $x_{\max}^{\mathrm{FH}}>2^{71}$: `0`.
- $q_x\ge0$: `0`; $q_{\mathcal B}\ge0$ on the proper branch: `0`;
  $q_{\max}\ge0$: `0`.
- The largest observed value was $x_{\max}^{\mathrm{FH}}=-3$, at source
  ordinal `6`, $(n,u,K,N)=(47,29,1,2)$.

### Cross-face raw-profile panel

- Distinct rows: `7,644`.
- Deduplicated row/scale comparisons: `25,869`.
- Exhaustive small-partition classifier audits for $u\le18$: `86`;
  failures: `0`.
- Cross-face counterexamples to the same-face runner-up: `0`.
- In all `25,869` comparisons the strongest lower-rank face had $r=z-1$.
- The minimum observed ratio of the cross-face log gap to the same-face gap
  was

  ```math
  \frac{\Delta_X^{\mathrm{cross}}}{\delta_X}
  =1.500062839149881537240068813\ldots
  ```

  at $(u,z,X)=(200,117,11051)$ on the pair scale. There

  ```math
  \delta_X
  =6.702884575566294817040775497\ldots\times10^{-6},
  ```

  and

  ```math
  \Delta_X^{\mathrm{cross}}
  =1.005474806691792488008979373\ldots\times10^{-5}.
  ```

### Radius-two transition window

- Preregistered near-margin band: `91/91` certified exclusions, `0`
  survivors, `0` unresolved.
- Outcome-triggered full joint domain: `5,802/5,802` certified exclusions,
  `0` survivors, `0` unresolved.
- The prior unique source winner with multiplicities $(9,5,2,1)$ moved from
  feasible margin $0.006352812505473024\ldots$ to radius-two margin
  $-0.009273926180993242\ldots$.
- The largest post-window certified upper margin was
  $-0.006089480927638458\ldots$. Its source multiplicities were
  $(10,4,2,0,1)$, equivalently run-tail profile $(17,7,3,1,1)$.
- The full range of post-window certified upper margins was
  $[-0.018651604262784938\ldots,-0.006089480927638458\ldots]$.

## Verification and artifacts

Focused implementation and independent-window tests passed (`7 passed`),
and Ruff passed. The all-record verifier independently reconstructs the
first-hit identities, complete profile domain, cylinder candidates, exact
assignments, scan counts, directed margins, and assignment fingerprints. It
completed all `66,575` declared record checks with `0` failures.

- Cascade manifest:
  `working_data/actual-orbit-packing/d04-cascade-01/probe-summary.md`
- Full-window manifest:
  `working_data/actual-orbit-packing/d04-window-full-01/probe-summary.md`
- Independent verifier:
  `working_data/actual-orbit-packing/d04-verify-01/probe-summary.md`
- First-hit replay SHA-256:
  `9c306a43c72c433a207cf04c07586c96412297cdafcb956d479b56a26fb2d4a6`
- Profile panel SHA-256:
  `42a7693233197a86c8d65b78db915171cd53c59059e60d2599ae0f56bad00be2`
- Full-window CSV SHA-256:
  `a8e13199e7dd1297bd6666b4cb70f967c930baf2eb342f36e7c94cfd03faf192`

The first-hit conclusion is restricted to the frozen bounded-delay shell.
The profile conclusion is restricted to the finite rows and scales above.
The radius-two conclusion is restricted to the finite balanced connected
transition domain at $(29,17,174)$ and remains an independent local-window
necessary condition, not full recurrence. No result is extrapolated to all
profiles, rows, scales, first-hit languages, or completed cycles.
