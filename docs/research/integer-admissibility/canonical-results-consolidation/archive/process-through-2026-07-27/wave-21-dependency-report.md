# IA Canonical Results Consolidation — Wave 21 Dependency Report

Date: 2026-07-24

Status: five-label minimum-root and terminal-overflow audit complete;
canonical families remain unnumbered

Wave 21 covers WU-R8--WU-R12.

## Dependency Closure

```mermaid
flowchart TD
    O[Exact orbit multiplication] --> R8[WU-R8 root locking]
    G[WFE-W8 Green measure] --> R9[WU-R9 carry change of measure]
    B[WU-R5 weighted balance] --> R9
    C[Canonical lift recurrence] --> R10[WU-R10 overflow rigidity]
    F[CRF-F8 quarter-tail lift zero] --> R11[WU-R11 overflow loss]
    R10 --> R11
    W[Positive bridge weights] --> R11
    R11 --> R12[WU-R12 carry-free suffix]
    R10 --> R12
```

## Reciprocal Minimality And Family Affinity

WU-R8 forms `family:minimum-root-locking`. It independently retains the
exact row threshold and its gcd-sensitive sufficient bounds forcing the
minimum-coordinate root to be the canonical AB root.

WU-R9 forms `family:green-carry-interface` but needs no independent result
code. It is the exact change of measure obtained by tilting the already
audited Green probability by $2^{-L_t}$; it supplies no sign/contact theorem.

WU-R10--WU-R12 form `family:terminal-overflow-geometry`. WU-R10 retains the
complete quantized lift/cylinder skew product and unique first-overflow
transition. WU-R11 independently converts a terminal overflow into a
macroscopic bridge rise and explicit loss. WU-R12 is their complete
high-return contrapositive, with the closing-prefix recurrence spelled out
as a canonical corollary.

Three of the five reviewed statements require independent canonical
coverage: WU-R8, WU-R10, and WU-R11. No new canonical number is reserved.

## Exact Boundary

- WU-R8 has no proved row-uniform locking-ratio bound.
- WU-R9 does not identify signed carry contacts.
- WU-R10 applies on the positive integral branch but does not force an
  overflow.
- WU-R11 assumes a terminal overflow and supplies no row-uniform high-floor
  premise.
- WU-R12 is conditional and does not classify the remaining prefix
  excursions arithmetically.
