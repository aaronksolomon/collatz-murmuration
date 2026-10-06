# IA Loss-Ladder Program Reconciliation

Date: 2026-08-02

Status: accepted Direction 06 strategy snapshot; theorem status remains
governed by the named results files

## Previous Program Position

Direction 05 made full-$D$ neutral-filter existence the lead coprime target:
from a nonzero full-zero positive legal profile with $\delta\ge41$, produce a
nonempty proper neutral upper filter. That formulation remains correct, but it
did not distinguish the arithmetic levels on which full-zero profiles can
occur.

State Packet 09 records the exact pre-ladder theorem state. It remains a
task-neutral historical handoff and is not retroactively rewritten.

## Proved Change

The audited loss-ladder return stays inside the existing SDP/SDN coordinates.
Its central object is the positive Frobenius mass of SDP-R18f.

- `SDP-R18g` proves that every positive full-zero profile lies on an exact
  quotient ladder with step four, equivalently a positive-loss ladder with
  step $24D$. Each rung contains at most one rooted profile.
- A proper neutral child exists exactly when the parent ideal contains the
  ideal of a decoded lower rung.
- `SDP-R18h` gives the strengthened $24D$ no-wrap criterion, forces every
  no-wrap profile above level one to have one bottom gap, gives the
  ground-rung separation gate, and bounds the fixed-row candidate window
  polynomially.
- `SDN-R3a` transports the same positive mass and ladder to the full
  torsion-sheet character, without reducing to the insufficient scalar core
  modulo $D_{\mathrm{red}}$.
- `SDN-R7a` proves reduced-ray mechanical-floor invariance and the exact
  no-new-decoding gate. `SDN-R7b` gives a low-rung oscillation gate only on
  the endpoint-zero concatenated-block domain.

The direct low-area certificates are useful calibrations and dependency
improvements. They do not select a different proof architecture.

## Accepted Coprime Closure Pair

For a decoded rung $j$, write $I_j^{\mathrm{lad}}$ for its unique legal ideal
when it exists.

The former neutral-filter debt is replaced by two exact interfaces.

1. **Higher-rung comparability.** For every cycle-facing decoded rung
   $j\ge1$, prove that some decoded lower rung $i<j$ satisfies
   $I_i^{\mathrm{lad}}\subsetneq I_j^{\mathrm{lad}}$.
2. **Ground-rung exclusion.** Prove that no cycle-facing full-zero legal
   profile occupies rung zero.

Together with the proved positive descent floor, these statements give the
closure sequence

```math
\text{positive-cycle profile}
\Longrightarrow
\text{decoded rung }j
\Longrightarrow
\text{descent through comparable lower rungs}
\Longrightarrow
j=0
\Longrightarrow
\bot.
```

This pair is weaker and more exact than demanding a neutral cap: it permits
any legal neutral upper filter and isolates the automatically atomic ground
rung.

## Accepted Noncoprime Sequence

The sheet branch is next after the coprime theorem pair.

1. Use proper-period reduction and reduced-front exclusion.
2. Prove a **no-new-level theorem**: a least-period full-row decoding cannot
   appear at a quotient whose reduced target does not decode, except through
   a classified sheet resonance that supplies legal descent or a proper
   period.
3. Extend the endpoint-zero low-rung oscillation gate to arbitrary
   torsion-sheet profiles with nonzero seam heights.
4. Exclude the remaining ground-rung sheet decoding and mixed
   seam--interior cancellation.

No unrestricted low-rung oscillation theorem is claimed.

## Demotions And Retained Boundaries

- Full-scale neutral-filter existence remains an equivalent umbrella
  formulation, but comparable-rung descent is the lead theorem interface.
- `CTF-CF41`, universal cap descent, and primitive cap classification remain
  stronger sufficient or alternate statements. They are secondary.
- Principal-cone paths, complementary resultants, prime-power gates,
  one-bottom-gap geometry, and cap flux are supporting mechanisms. None
  replaces the two lead coprime debts without a proved connector.
- The positive ladder does not apply to the higher-rank negative branch.
- Interior-boundary complexity is an accepted research split, not a theorem:
  sparse boundaries suggest resultants; complex boundaries suggest ordered
  multiple hitting.

## Governance

[`ia-directions-06.md`](../directions/ia-directions-06.md) is the active
strategy epoch. Direction 05 remains frozen provenance. Mathematical claims
remain governed by the SDP, SDN, CTF, and canonical results files and by the
repository theory result index.
