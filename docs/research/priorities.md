# Research Priorities

Date: 2026-08-02

Status: active mathematical queue under IA Direction 06

Repository work is tracked in [`../../TODO.md`](../../TODO.md). Strategy and
theorem status are governed by:

- [`integer-admissibility-directions.md`](./integer-admissibility/integer-admissibility-directions.md)
- [`ia-directions-06.md`](./integer-admissibility/directions/ia-directions-06.md)
- [`ia-loss-ladder-program-reconciliation-2026-08-02.md`](./integer-admissibility/snapshots/ia-loss-ladder-program-reconciliation-2026-08-02.md)
- [`signed-descent-polygon-results.md`](./integer-admissibility/signed-descent-polygon/signed-descent-polygon-results.md)
- [`signed-descent-noncoprime-results.md`](./integer-admissibility/signed-descent-noncoprime/signed-descent-noncoprime-results.md)

[`State Packet 09`](./integer-admissibility/state-packets/ia-state-packet-09.md)
is the pre-ladder task-neutral handoff, not the current strategy authority.

Computation must answer a stated structural question on the smallest deciding
domain; it does not select the proof architecture.

## Established — Current Spine

`SDP-R18g` places every nonzero coprime full-zero profile on an exact loss
ladder

```math
W_{+}(I(L))
=
W_{\mathrm{ground}}(n,u)
+
24D\operatorname{lev}_{4D}(L).
```

Each rung has at most one rooted profile. A proper neutral child is exactly a
contained decoded lower rung. `SDP-R18h` supplies the no-wrap bottom-gap
restriction, ground separation gate, and polynomial row window.

`SDN-R3a` proves the full-sheet positive ladder. `SDN-R7a` proves reduced-ray
floor invariance and the no-new-decoding gate; `SDN-R7b` remains restricted
to endpoint-zero concatenated blocks. Under SDP-R8/SDN-R8's stated imports, a
hypothetical positive-cycle profile has $\delta\ge41$.

## P0 — Higher-Rung Comparability

For every cycle-facing decoded rung $j\ge1$, prove that some lower decoded
rung is contained in it:

```math
\exists\,i<j:
\qquad
I_i^{\mathrm{lad}}\subsetneq I_j^{\mathrm{lad}}.
```

Equivalently, produce a legal upper filter of mass $24(j-i)D$. Split the
proof between one-bottom-gap no-wrap atoms, level-one multi-bottom profiles,
and the wrap/skip-multiple branch.

## P0 — Ground-Rung Exclusion

Exclude the single possible decoded profile at level zero on every
hypothetical positive-cycle row. Use the exact ground mass, separation gate,
and row arithmetic without treating their present lower bounds as a
contradiction.

Together, the two P0 theorems force finite descent through decoded rungs and
then exclude its endpoint.

## P1 — Sheet No-New-Level Rigidity

1. Strengthen the no-new-decoding gate: exclude every least-period cofactor
   decoding absent on the reduced row, or turn it into a proper period or
   comparable lower sheet rung.
2. Extend the low-rung oscillation gate from endpoint-zero concatenated
   blocks to general torsion-sheet profiles with seam heights.
3. Control mixed seam--interior cancellation and exclude the remaining
   ground-rung sheet decoding.

The proof must retain the full sheet character and nonsplit cofactor
coupling.

## P1 — Boundary Complexity And Full-$D$ Coordination

Use complementary resultants for sparse nonterminal boundaries and ordered
filter paths for complex boundaries, but treat this split as heuristic until
an exhaustive theorem is proved. Every prime-power, path, or carry argument
must return one comparable legal lower rung modulo all of $D$.

## P2 — Cap And Local Specializations

`CTF-CF41`, universal cap descent, primitive cap classification, cap flux,
tight rays, peel debt, interval transfer, and low-height pins are stronger or
supporting interfaces. Pursue them only when they discharge a P0/P1 debt.

Any proposed cap mechanism must account separately for cap-visible drops
$d_-$ and cap-invisible flat defects $f_1$.

## Proof-Facing Finite Certificates

Keep finite fronts symbolic until a proved reduction specifies the exact
domain. Focused checkers must preserve streamed rows, logs, metadata, and one
factual summary. Low-area and sparse-boundary certificates calibrate the
resultant branch; they do not establish the uniform rung theorem.

## Parked Or Demoted Work

- Cap deletion as an induction lowering $\delta$.
- Proper-quotient minimal-atom rank or shortest-source pins as full-$D$
  closure.
- Coprime rank-three classification; this case is closed.
- Full-scale neutral-filter existence as an undifferentiated lead target; it
  is retained as the umbrella resolved by the two P0 rung debts.
- CTF-CF41, sharp CTF-C2, universal tight-ray return, height-two
  classification, and broad same-bridge acyclicity as lead targets.
- Broad bridge, residue, Hensel-tail, selector, or free-mixing censuses without
  a theorem-facing falsification predicate.

Earlier rankings remain historical provenance in dated snapshots and work
ledgers; they are not current routes to reopen.
