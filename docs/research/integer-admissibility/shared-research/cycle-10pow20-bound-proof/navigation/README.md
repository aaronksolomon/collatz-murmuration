# Positive-Cycle $10^{20}$ Bound Proof Workspace

Date opened: 2026-08-11

Status: active proof-target workspace; no new theorem is claimed here

## Purpose

This workspace isolates the quantitative target

```math
u>10^{20}
```

for every hypothetical nontrivial positive integer Collatz cycle, where $u$
is the odd-step count in the least parity period.  It does not replace the
general IA program or claim positive-cycle exclusion.

The first theory handoff is the companion prompt
[`ia-cycle-10pow20-proof-target-2026-08-11.md`](../prompts/ia-cycle-10pow20-proof-target-2026-08-11.md).
Supply it together with
[`IA State Packet 12`](../../../state-packets/archive/packet-12/ia-state-packet-12.md).

Local source and audit locators are recorded separately in
[provenance.md](../reference/provenance.md).

## Current Reduction

The verified basin below $2^{71}$ converts the contrary assumption
$u\le10^{20}$ into

```math
0<\varepsilon_{n,u}
<10^{20}\log_2\!\left(1+\frac1{3\cdot2^{71}}\right)
=0.0203668372\ldots.
```

Existing coprime support and noncoprime sheet-loss bounds then force every
such cycle-facing full-zero profile into the exposed higher-rung branch.  A
sufficient remaining theorem is quantitative carry completion, or an
equivalent direct exclusion, for exposed primitive full-zero order-Apéry
atoms in this near-critical band.

## Scope Boundary

- No computation, runner, output placeholder, or detached process belongs to
  this direct theory handoff.
- Proved imports and open implications are separated in the dated prompt.
- Any returned proof proposal must be audited against the governing SDP, SDN,
  OAC, and Packet 12 sources before promotion.
- Strategy selection remains open; carry completion is a sufficient interface,
  not a prescribed proof architecture.
