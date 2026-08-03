# Research Priorities

Date: 2026-08-03

Status: active mathematical queue under IA Direction 07

Repository work is tracked in [`../../TODO.md`](../../TODO.md). Strategy and
theorem status are governed by:

- [`integer-admissibility-directions.md`](./integer-admissibility/integer-admissibility-directions.md)
- [`ia-directions-07.md`](./integer-admissibility/directions/ia-directions-07.md)
- [`ia-order-apery-carry-program-reconciliation-2026-08-03.md`](./integer-admissibility/snapshots/ia-order-apery-carry-program-reconciliation-2026-08-03.md)
- [`order-apery-carry-results.md`](./integer-admissibility/order-apery-carry/order-apery-carry-results.md)
- [`signed-descent-polygon-results.md`](./integer-admissibility/signed-descent-polygon/signed-descent-polygon-results.md)
- [`signed-descent-noncoprime-results.md`](./integer-admissibility/signed-descent-noncoprime/signed-descent-noncoprime-results.md)

[`State Packet 09`](./integer-admissibility/state-packets/ia-state-packet-09.md)
is the pre-ladder task-neutral handoff, not the current strategy authority.

Computation must answer a stated structural question on the smallest deciding
domain; it does not select the proof architecture.

## Established — Common Positive Spine

`OAC-R1`--`OAC-R2` place every positive gcd branch on the strip
$0<z=n-u<u$, $D=2^n-3^u>1$, in one full-row weighted triangle. Every decoded
ideal has normalized mass

```math
S_{+}(I_j)=G+jD,
\qquad
0<G<D,
```

and a proper child is full zero exactly when the removed upper filter has
mass $rD$.

`OAC-R4` proves the exact no-wrap/exposed split and confines every
cycle-facing no-wrap survivor to rung zero or one. `OAC-R5` proves that every
nonprincipal inclusion-minimal crossing filter is either an exact $D$ hit or
has mass in

```math
\left(D,\frac{r}{r-1}D\right),
```

with an at-most-$2r-1$ principal-token path. `OAC-R6` proves conditionally
that ER plus MCC closes the positive-cycle problem.

## P0 — Extremal Rigidity

Exclude every cycle-facing no-wrap decoded ideal on rungs zero and one.

- **Coprime:** solve the weighted bottom-antichain variational problem using
  the primitive residue, first-phase pin, and at least $934$ bottom cells.
  Equality-case and near-minimizer shape rigidity matter more than another
  coarse constant.
- **Noncoprime:** exclude or period-reduce the remaining two-rung new
  decodings after applying SDN-R7e--SDN-R7i. Do not reopen one-bottom,
  seam-only, two-sheet sparse-ground, or already localized boundary cases.

The stronger statement that every decoded noncoprime full-zero profile below
$2D$ is sheet-periodic is optional and is not assumed.

## P0 — Monotone Carry Completion

For every cycle-facing exposed decoded ideal, produce a proper upper filter
of mass $rD$, $1\le r\le j$, or exclude the parent directly.

Record two independent coordinates:

1. first-crossing corner rank: principal, bounded, or large; and
2. parent carry access: locked or open.

Use exact principal-cone/resultant arithmetic on bounded corner rank. On
large corner rank, convert OAC-R5's near-$D$ overshoot into a legal exchange
or a bounded-corner reduction. Carry-locked parents require direct decoder
exclusion; carry-open parents require an order-contained lower decoding.

## P1 — Typed Sheet Connector

On the no-wrap branch, prove two-rung new-decoding rigidity. On the exposed
branch, coordinate transverse sheet and strict-interior carries into one
full-$D$ legal filter.

`SDN-R7a` already forces least-period survivors to be genuinely new
decodings. `SDN-R7c` supplies the arbitrary-seam transverse loss,
`SDN-R7d` supplies exact binary seam-prefix carry, and `SDN-R3b` excludes
pure seam-only neutrality. Mixed seam--interior cancellation remains open
inside carry completion, not as a separate top-level program.

## P2 — Supporting Exact Mechanisms

Cap flux, `CTF-CF41`, complementary resultants, prime-power coordination,
tight rays, interval transfer, and low-height pins remain available only when
they discharge ER, MCC, or the typed sheet connector. Cap-specific closure
is a stronger possible construction of MCC, not the final theorem statement.

The all-rank negative-determinant atomic classification remains a separate
debt unaffected by the positive cone.

## Proof-Facing Finite Certificates

Run a probe only after a precise packed-shape exchange, bounded-corner finite
reduction, or two-rung sheet claim defines its falsification predicate and
domain. Preserve streamed records, logs, metadata, detached launch commands,
and one factual multi-run summary. No new empirical result was supplied by
the current unification return.

## Parked Or Demoted Work

- Adjacent-rung monotonicity as a lead theorem.
- Exterior descent rank as a neutral-filter selector.
- Full-scale neutral-filter existence without the no-wrap/exposed split.
- Independent $D_{\mathrm{red}}/D_{\mathrm{cof}}$ cancellation as the
  statement-level architecture.
- Pure seam classification; seam-only neutrality is already closed.
- Better period/support constants without equality-case or shape control.
- Broad bridge, rank, residue, or filter censuses without a theorem-facing
  predicate.

Earlier rankings remain historical provenance in dated snapshots and work
ledgers; they are not current routes to reopen.
