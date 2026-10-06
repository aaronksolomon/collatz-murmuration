# IA Canonical Results Consolidation — Wave 2 Dependency Report

Date: 2026-07-22

Status: reviewed dependency-closed arithmetic-obstruction wave

This report is the reviewable companion to
[`wave-2-dispositions.csv`](./wave-2-dispositions.csv). It surveys the exact
chord, prime-depth, and low-cardinality coset results deferred by wave 1:
CBR-R10--CBR-R12 and CBR-R15.

## 1. Dependency Closure

```mermaid
flowchart TD
    CBR2[CBR-R2 Knight boundary and unit] --> CBR10[CBR-R10 chord determinants]
    RBN7[RBN-R7 rational Green inverse and distinguished depth] --> CBR11[CBR-R11 rational chord blocks]
    CBR2 --> CBR11
    CBR4[CBR-R4 odd-integral representative] --> CBR11
    CBR10 --> CBR11
    CBR9[CBR-R9 contracted span circuit] --> CBR12[CBR-R12 prime-depth span rigidity]
    RBN7 --> CBR12
    CBR2 --> CBR15[CBR-R15 chord order and cosets]
```

Every dependency in this graph was already admitted by the pilot or wave 1.
In particular, CBR-R11 uses RBN-R7.4 and CBR-R12 uses RBN-R7.6b; these are
subresults of the already audited RBN-R7 family, not new unsurveyed RBN
labels. The wave is therefore dependency closed with four new stable labels.

## 2. Canonical Admission

The four results become IA-R6 with visibly separate domains:

1. **Row chord arithmetic.** Every coprime positive-$D$ row has exact Knight
   chord determinants and a full prime-power resonance restriction.
2. **Positive rational chord geometry.** A legal bridge with positive
   rational repayment has an octave-ordered rational inverse boundary and an
   all-chord discrepancy bound. Integer admissibility is required only for
   the odd-integral orbit upgrade.
3. **Contracted prime-depth obstruction.** Every CBR-R9 span circuit has
   rank-one modular kernels, uniform partial-depth numerator valuations, and
   a single scalar divisibility criterion. No boundary-admissibility
   hypothesis is used.
4. **Low-cardinality chord cosets.** At every $p\mid D$, multiplicative
   order and exact coset membership decide the declared one-chord and
   two-chord equations.

The branches share the Knight unit and determinant-$D$ arithmetic, but their
hypothesis sets are not merged. In particular, rational positivity does not
follow from row arithmetic, and the contracted scalar obstruction does not
require it.

## 3. Compression Decision

All four source results are recorded as direct canonical corollaries because
IA-R6 states their complete conclusions and preserves their scopes. No
intermediary bridge lemma is needed and no additional decimal RT result is
required: these results are native arithmetic refinements rather than missing
consequences of RT-R7.

The source files remain the governing detailed proofs. IA-R6 supplies a
single theorem-facing location and a compact proof organized by the four
domains.

## 4. Exact Boundary

This wave proves no coefficientwise positivity theorem, no legal-source
realizability theorem, and no general many-chord exclusion. The CBR-R15 coset
criteria decide only the displayed anchored one-chord and homogeneous
two-chord relations. CBR-R12's scalar criterion decides integrality of the
declared contracted system, not legality or positivity of a reconstructed
bridge.

## 5. Verification Boundary

The focused structural audit checks exact four-label coverage, unique labels,
allowed dispositions, IA-R6 targeting, source-path existence, and source
heading anchors. Mathematical implication remains governed by the source
proofs and the IA-R6 derivation.
