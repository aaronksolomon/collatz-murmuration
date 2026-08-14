# Actual-Orbit Packing

Status: active post-Packet-12 theorem workspace; local theory results through
`AOP-R33`; current corrected Packet 12.3 remains frozen at its pre-Direction-04
handoff identity

This workspace records the actual-orbit consequences extracted from the first
theory response to frozen State Packet 12 and its cokernel-corrected follow-up.
It separates integer-state packing, first-hit order, local-minimum excursions,
two--three-adic cylinders, valuation-class packing, and the affine trace
identity from the fixed-row bridge representations assessed in Direction 10.

## Governing Files

- [Current directions](./actual-orbit-packing-directions.md)
- [Results](./actual-orbit-packing-results.md)
- [First-return proof and claim audit](./actual-orbit-packing-proof-audit-2026-08-11.md)
- [Corrected-follow-up proof audit](./actual-orbit-packing-corrected-followup-proof-audit-2026-08-11.md)
- [D1--D2 synthesis proof audit](./actual-orbit-packing-d1-d2-synthesis-proof-audit-2026-08-12.md)
- [Direction-02 return and data audit](./AOP-D02-return-audit.md)
- [Direction-03 post-correction return audit](./AOP-D03-return-audit.md)
- [Direction-04 post-compute return audit](./AOP-D04-return-audit.md)
- [Direction-04 adaptive cascade return](./prompts/AOP-D04-cascade-return.md)
- [Work ledger](./actual-orbit-packing-work.md)
- [External source register](./sources.md)
- [Theory snapshot](./snapshots/README.md)
- [Factual verification return](./prompts/2026-08-11-aop-followup-verification-return.md)
- [Deterministic arithmetic/cylinder verifier](../../../../tools/verify_aop_followup.py)

The run-tail envelope optimization is solved by `AOP-R15`. Direction 04 is
governed by `AOP-R28`--`AOP-R33`: proper first hits occupy an exact solution
lattice and, under the verified basin, begin only at
$K\ge72{,}057{,}431{,}991$; every fixed optimizer transition count is
eventually excluded; surviving optimizer words have at least logarithmic
transition complexity; and pair matching is first-order noncoercive on the
full-first-return scale. The live split is exact proper-first-hit lattice
exclusion versus primitive zero displacement. `AOP-R33` restores the raw
optimizer against matching only within the maximal-run face
$b_1^{\mathrm{tail}}=z$ under its explicit gap condition. No cycle exclusion
is claimed.
