# IA Canonical Results Consolidation — Wave 24 Dependency Report

Date: 2026-07-24

Status: eight-label ABC Layer 1 wall and determinant-ray audit complete;
canonical families remain unnumbered

Wave 24 covers L1-R0--L1-R7.

## Dependency Closure

```mermaid
flowchart TD
    L03[L0.3 survivor strip] --> R0[L1-R0 window entry]
    F[Mechanical floor differences] --> R1[L1-R1 rotation coding]
    R1 --> R2[L1-R2 integer depth]
    R1 --> R3[L1-R3 main determinant cylinder]
    R1 --> R4[L1-R4 wall neighborhood]
    R3 --> R5[L1-R5 determinant-one forcing]
    D[Determinant-one parent and seed] --> R6[L1-R6 chain invariance]
    R5 --> R7[L1-R7 positive-defect perturbation]
    R6 --> R7
```

## Reciprocal Minimality And Family Affinity

L1-R0 is the direct near-critical-window corollary of the already audited
Layer 0 survivor strip.

L1-R1--L1-R4 form `family:sturmian-wall-geometry`. L1-R1 retains the general
mechanical rotation coding and connected factor cylinders. L1-R2 is its
integer-coordinate restatement. L1-R3 and L1-R4 independently retain the
intrinsic determinant form of the main radius-three cylinder and the complete
three-word wall-neighborhood partition.

L1-R5--L1-R7 form `family:determinant-ray-geometry`. L1-R5 is the immediate
depth-one specialization of L1-R3, and L1-R6 is the affine determinant/margin
identity along a selected chain. L1-R7 independently retains the exact
positive-defect cylinder-survival threshold used by the later arrival-region
theorem.

Four of the eight reviewed statements require independent canonical
coverage: L1-R1, L1-R3, L1-R4, and L1-R7. No new canonical number is
reserved.

## Exact Boundary

- Every result concerns the mechanical AB comparison word, not an arbitrary
  cycle parity word.
- L1-R0 supplies window entry but not universal parent selection.
- L1-R3--L1-R4 require determinant-depth localization before their finite
  contexts apply.
- L1-R5--L1-R7 concern preselected parent rays and do not exhaust survivor
  rows.
- Cycle-witness transport and endpoint dominance remain Layer 2 debts.
