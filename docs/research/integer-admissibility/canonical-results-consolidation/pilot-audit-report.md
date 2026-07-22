# IA Canonical Results Consolidation — Pilot Audit Report

Date: 2026-07-22

Status: narrow pilot complete; Phase D partial draft authorized

This report closes the pilot specified by
[`ia-canonical-results-consolidation-todo.md`](../ia-canonical-results-consolidation-todo.md).
It does not promote a complete canonical IA result list. The permanent source
results remain authoritative beneath the consolidation layer.

## 1. Coverage

The authoritative dataset contains 37 unique stable labels:

- RE-R1--RE-R6;
- RT-R1--RT-R8, including RT-R7.7--RT-R7.9;
- CRF-R35 and CRF-R47--CRF-R50;
- RBN-R7 and RBN-R12d;
- CBR-R2--CBR-R4, CBR-R16.1--CBR-R16.4, and
  CBR-R17.1--CBR-R17.6.

Every label has exactly one disposition in
[`pilot-dispositions.csv`](./pilot-dispositions.csv). The generated
[`pilot-crosswalk.md`](./pilot-crosswalk.md) supplies both source-to-canonical
and canonical-to-source views from that dataset.

## 2. Gate Decisions

### Gate A — Passed

Every pilot label resolves to one governing source statement with its exact
status, domain, canonical target, dependency role, and normalization notes.
The crosswalk generator rejects missing, extra, or duplicate pilot labels.

### Gate B — Passed

The audit fixes physical, odd-phase, temporal, Knight, reduced-block, and
sheet orders. T1--T10 prove the required eliminations, gauges, unit factors,
boundary normalizations, positive CRT shift, endpoint derivative, exact
coprime quotient comparison, and reduced-block negative comparison.

The following non-compressions are intentional:

- filtered integral monodromy splitting is not replaced by a scalar RT
  quotient;
- legal boundary decoding and nested-layer geometry are not inferred from an
  arbitrary signed boundary pair;
- positive primitive orbit repayment and least-period support are not
  inferred from unrestricted sheet repayment; and
- the $d$ reduced $D_0$ blocks are not identified with the cyclic order-$D$
  sheet quotient.

### Gate C — Passed For The Pilot

The four proposed core families form an acyclic dependency order

```math
\mathrm{IA\text{-}R1}
\longrightarrow
\mathrm{IA\text{-}R2}
\longrightarrow
\mathrm{IA\text{-}R3}
\longrightarrow
\mathrm{IA\text{-}R4}.
```

Every equivalent realization and corollary has an explicit proof surface.
Each family uses a proved RT-centered core plus a canonical companion register
for valuable results not implied by RT. This structure preserves full source
hypotheses rather than weakening companion theorems for compression.

## 3. Accepted Compressions

1. RE-R5's bridge gauge and CRF-R35's Green equation are one checked
   coordinate realization.
2. RE-R3 and CRF-R47 have one lifted-height character, with the unit
   $3^{u-1}$ retained for value comparisons.
3. CRF-R50 is the direct endpoint derivative of that lifted-height character.
4. At $d=1$, the RT quotient is exactly RE-R4's two-relation Knight quotient.
5. The $d=1$ RT inner boundary is the CBR boundary class after the explicit
   degree-$<u$ wrap correction.
6. RT-R8 is the exact cyclic derivative of CRF-R48 block loss on their shared
   concatenated reduced-block domain.
7. CBR-R16.1--CBR-R17.6 are direct RT-R7.7--RT-R7.9 corollaries with
   CBR-R13.5 supplying the declared geometric weights and cap.

## 4. Retained Canonical Companions

The Phase D document must retain these source results visibly:

- RE-R1, RE-R2, RE-R4, and RE-R6;
- RT-R5 where its WU-R4 import and representative limitations matter;
- CBR-R2, CBR-R3, and CBR-R4;
- CRF-R48; and
- RBN-R12d as a negative boundary.

CRF-R49 remains outside the four-family pilot target because its exact proof
depends on CRF-R46 outside the authorized source population. It remains
listed in the crosswalk with no proposed pilot target.

## 5. Normalization Repairs

- Physical, temporal, Knight, and sheet orders are explicit.
- The CRF-R47 value comparison retains the unit $3^{u-1}$.
- The CBR boundary retains the term $-d_0(Y^u-2)$ selecting its polynomial
  representative.
- Least-positive CRT representatives are related to RT least-nonnegative
  representatives by the full-modulus affine shift of RT-R7.7.
- Original coordinate weights $\Phi_i$ are distinguished from digit weights
  $W_i=\Phi_iN_i$.
- RBN reduced blocks and RT sheets are separated by their determinant and
  cokernel structures.

## 6. Verification

The pilot validator confirms exact 37-label coverage, unique labels, allowed
dispositions and targets, source-path existence, and source-label resolution.
Focused exact tests cover:

- the positive/nonnegative CRT affine conjugacy and budget identity;
- multi-edge window composition and two-sided pin modulus;
- the $d=1$ RT/RE quotient identity;
- the CBR boundary wrap normalization; and
- the reduced-block/full-sheet determinant distinction.

The pilot documents pass the repository math-notation check. No empirical
result is used in a proof dependency.

## 7. Phase D Boundary

Phase D may create `../ia-canonical-results.md` with only the four reviewed
families and their companion registers. That file must be labeled as a partial
canonical draft. Before complete promotion, the remaining IA result files
must be surveyed in dependency-ordered waves and every admitted label must
receive a disposition.

The pilot proves no legal noncoprime lift theorem, pin-perfect exclusion,
row-uniform pin radius, high-rank closure, or global Collatz cycle exclusion.
