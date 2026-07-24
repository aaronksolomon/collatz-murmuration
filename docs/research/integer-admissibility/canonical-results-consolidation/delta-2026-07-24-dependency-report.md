# IA Canonical Results Consolidation — 2026-07-24 Source Delta

Date: 2026-07-24

Status: three post-baseline result labels audited; two prior CBR dispositions
reconciled; canonical families remain unnumbered

This named delta reconciles the theorem-source commit `f8e2309` without
reopening the frozen `29a30c5` population. It adds CC-R7a, CC-R7b, and
CRF-R6a, and updates the already audited CBR-R5 and CBR-R7 records after
their source correction.

## Dependency Closure

```mermaid
flowchart TD
    C3[CC-R3 rational cycle] --> C7A[CC-R7a strict cycle strip]
    C6[CC-R6 positivity iff D>0] --> C7A
    C7[CC-R7 repetition theorem] --> C7B[CC-R7b odd-coordinate period test]
    R6[CRF-R6 legal bridge language] --> R6A[CRF-R6a unique coprime root]
    CP[Coprime centered-prefix lemma] --> R6A
    R5[CBR-R5.1--CBR-R5.5 finite packing] --> R56[Corrected CBR-R5.6]
    LA[Laurent Corollary 2] --> R57[New CBR-R5.7 cycle corollary]
    R56 --> R57
```

## Canonical Dispositions

CC-R7a and CC-R7b attach as proved corollaries to
`family:affine-cycle-foundations`. The strict strip is the cycle-domain
reduction repeatedly assumed by later IA results. The odd-coordinate
criterion is the deterministic least-period specialization. Both complete
statements are recovered from the existing affine-cycle foundation with the
new source proofs, so neither needs an independent code.

CRF-R6a attaches to `family:mechanical-root-bridge-geometry` and remains
independently citable. CRF-R6 gives the legal bridge language but explicitly
does not give uniqueness among maximum roots. CRF-R6a proves uniqueness on
coprime rows and removes the plateau tie-break there.

CBR-R5 remains an independent canonical companion. Its asymptotic statement
is now correctly sequence-quantified: $u_j\to\infty$ and
$\log(1/\delta_j)=o(\sqrt{u_j})$ imply the plateau-rank bound. The new
CBR-R5.7 imports Laurent to discharge that hypothesis for sequences of
hypothetical nontrivial positive cycles. Finite CBR-R5.1--CBR-R5.5 remain
internal and unchanged.

CBR-R7 remains a corollary of IA-R5. Its corrected terminology is “positive
quotient and strict factor-two ordering”; no mathematical disposition
changes.

## Deferred Manuscript-Local Result

The strengthened all-row LRX.1 zero-bridge exclusion is not included in this
delta. Its governing manuscript derivation is still uncommitted and contains
the strengthening from least-period exclusion to all-row exclusion. The
matching theory-index hunk remains unstaged. Once that manuscript theorem is
checkpointed, it should receive its own named delta audit against CRF-F7 and
the rank-zero family.

## Exact Boundary

- CC-R7a applies to nontrivial positive cycles, not arbitrary positive-$D$
  rows.
- CC-R7b assumes a positive integral cyclic profile with an odd coordinate.
- CRF-R6a is coprime only.
- CBR-R5.7 is externally dependent on Laurent; it is not an internal
  consequence of the finite packing inequalities alone.
