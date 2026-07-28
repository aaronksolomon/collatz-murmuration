# IA Canonical Results Consolidation — Wave 25 Dependency Report

Date: 2026-07-24

Status: five-label ABC Layer 1 arrival and parent-anchor audit complete;
canonical families remain unnumbered

Wave 25 covers L1-R8--L1-R12 and completes the ABC Layer 1 result file.

## Dependency Closure

```mermaid
flowchart TD
    L0[L0.3 survivor strip] --> R8[L1-R8 boundary slack]
    R7[L1-R7 defect perturbation] --> R9[L1-R9 arrival regions]
    CF[Continued-fraction approximation criterion] --> R9
    R3[L1-R3 main determinant cylinder] --> R10[L1-R10 CF-small class]
    L0 --> R10
    E[Cleared endpoint inequalities] --> R11[L1-R11 integer slack]
    P[Determinant-one parent segment] --> R12[L1-R12 factorization]
    R12 --> R11
```

## Reciprocal Minimality And Family Affinity

L1-R8 is the direct affine deficit/slack identity behind the Layer 0
survivor scale. It remains a corollary in `family:determinant-ray-arrival`.
L1-R9 independently retains the exact same-cylinder and CF-small arrival
indices and their long wide-window handoff region.

L1-R10 forms `family:cf-small-determinant-classification`. Its bounded-defect,
continued-fraction-quality, survivor-tree, and Diophantine-ray conclusions
are independently reusable; the wide-window complement stays open.

L1-R11--L1-R12 form `family:parent-anchor-endpoint-interface`. They retain
the conditional integer-slack reduction and exact parent-anchor transport
factorization. Their hypotheses explicitly do not assert endpoint dominance,
universal parent selection, or cycle-witness transport.

Four of the five reviewed statements require independent canonical coverage:
L1-R9--L1-R12. No new canonical number is reserved.

## Exact Boundary

- L1-R8 is only a necessary scale condition for positive-defect survivors.
- L1-R9--L1-R10 cover selected determinant rays and leave the wide-window
  branch unresolved.
- L1-R11 is conditional on the stated endpoints actually dominating.
- L1-R12 applies to determinant-one parent alignment only.
- Layer 1 supplies no universal parent selection or transport from an
  arbitrary hypothetical cycle into the mechanical endpoint interface.
