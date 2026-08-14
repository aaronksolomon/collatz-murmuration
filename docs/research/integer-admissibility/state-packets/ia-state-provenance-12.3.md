# IA State Packet 12.3 — Provenance Companion

Date opened: 2026-08-13

Correction pass accepted: 2026-08-13

Status: provenance for current corrected Packet 12.3

## Current Artifact

- path: [`ia-state-packet-12.3.md`](./ia-state-packet-12.3.md)
- line count: `2,881`
- byte count: `87,046`
- SHA-256: `9c229d6af958632681068122fda3b664c899c64452051e6c350a92b4f6228884`
- revision base: frozen handoff
  [`ia-state-packet-12.2.md`](./ia-state-packet-12.2.md)
- revision type: accuracy and canonical-notation correction; no theorem-status,
  finite-result-promotion, or strategy change

Packet 12.3 is self-contained. Source inventory, correction history, and
validation remain in this companion rather than the packet body.

## Frozen Base Boundary

Packet 12.2 had already been used as a handoff and was not edited. Its frozen
identity remains:

- line count: `2,877`;
- byte count: `86,203`; and
- SHA-256: `0620634957077baa14531378f2fbd06dc288f5a4491f049b5a22da841c183f00`.

Packet 12.3 is a copy-derived successor, not a replacement of that historical
artifact. Packet 12.2's provenance companion continues to govern its exact
use boundary.

## Correction Boundary

The pass preserves Packet 12.2's theorem spine, result statuses, hypotheses,
finite-evidence boundaries, open interfaces, and request-neutral ordering. It
corrects the following AOP presentation defects:

1. The transition-scale return compares the logarithmic matching functional
   with the commensurate demand $\log\Lambda_{n,u}$, and defines
   $x_{\mathrm{crit}}$ at that boundary.
2. Optimizer transition compression uses the typed block count
   $\tau_{\mathrm{tr}}$, odd-run multiplicities $m_\ell^{\mathrm{run}}$, and
   balanced matrix $N_{k\ell}$ with the correct row and column marginals.
3. The first-hit shell return uses zero-based physical odd positions $j_t$,
   the typed diagnostic $\operatorname{LiftRatio}_{\mathrm{FH}}$, and the
   terminal-even congruence with $\ell_{\mathrm{even}}$, $x_{\min}$, and
   $D_u$ explicitly defined.
4. AOP imports use $e_{\mathrm{FH}}$ for first-hit displacement,
   $r_{\mathrm{def}}$ for local-minimum count, $x_\star$ for the declared
   matching threshold, $x_{\mathrm{cap}}$ for an aggregate-capacity cutoff,
   and $b_k^{\mathrm{tail}}$ for the run-tail profile.
5. The imported `AOP-R19` row family uses a theorem-local sequence index
   $\nu$, while `AOP-R20` reuses the established excursion quantities
   $n_i^{\mathrm{exc}}$ and $\varepsilon_i^{\mathrm{exc}}$ instead of
   overloading the reserved rational-prime and valuation symbols.

The governing AOP result source received the same notation repairs. One
substantive typographical error in its `AOP-R5` proof was also corrected:
the exact valuation-$k$ progression has spacing $2^{k+1}$, not $2^{j+1}$.
No displayed conclusion changed.

## Governing Sources And Import Audit

The imported AOP layer was checked against
[`actual-orbit-packing-results.md`](../actual-orbit-packing/actual-orbit-packing-results.md),
including the hypotheses and scope guards of `AOP-R1`--`AOP-R27`. The current
Direction-03 interface was checked against
[`AOP-DIR-03.md`](../actual-orbit-packing/directions/AOP-DIR-03.md), and both
compute returns were checked against their durable exact-statistics and scope
statements.

External imports and comparison-only sources remain governed by Packet 12.2's
provenance and the
[`AOP source register`](../actual-orbit-packing/sources.md). Packet 12.3 makes
no new external import and changes no imported hypothesis or conclusion.

## Symbol Scope

The [`IA canonical symbol glossary`](../ia-canonical-symbol-glossary.md)
registers only IA-wide persistent semantic families. The AOP first-hit,
prefix, cylinder-capacity, matching-threshold, transition-matrix,
terminal-even, and run-tail notation remains family-local and is defined in
the governing AOP results or at its point of use in Packet 12.3. The audit
checked those symbols for collisions with the global registry; it did not
promote them into it. Compute-only
`\operatorname{LiftRatio}_{\mathrm{FH}}` remains local to its return.

## Validation

Final validation record:

- frozen Packet 12.2 identity unchanged: passed;
- Packet 12.3 equation tags unique: passed (`180/180`);
- balanced fenced blocks: passed (`494` fences);
- packet-body repository-link exclusion: passed (`0` links);
- `AOP-R1`--`AOP-R27` statement, hypothesis, and scope cross-check: passed;
- D03 compute-return units and transition marginals: passed;
- AOP family-local notation and global-registry collision check: passed;
- focused Packet 12.2/12.3 and AOP verifier tests: passed;
- trailing-whitespace and diff checks: passed.

No full repository test suite was run; repository policy limits this
documentation and focused-verifier pass to directly affected tests.
