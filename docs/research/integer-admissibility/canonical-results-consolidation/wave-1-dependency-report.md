# IA Canonical Results Consolidation — Wave 1 Dependency Report

Date: 2026-07-22

Status: reviewed dependency-closed survey of the current low-height and
closest-row proof surface

This report is the reviewable companion to
[`wave-1-dispositions.csv`](./wave-1-dispositions.csv). It surveys the first
post-pilot wave selected by the live IA-04 debts: legal bridge geometry,
low-height positivity and contraction, positive span budgets, closest-row
localization, and the exact counterexample to a tempting span--pin closure.
It does not claim that the remaining IA result files have been surveyed.

## 1. Wave Boundary

The wave contains nineteen stable source labels:

- CRF-R6 and CRF-R8;
- CBR-R5--CBR-R9, excluding the family gap only because each displayed label
  is separately audited;
- CBR-R13, CBR-R14, CBR-R18.1--CBR-R18.5, and
  CBR-R19.1--CBR-R19.4; and
- CBR-C2.

CBR-R10--CBR-R12 and CBR-R15 are deliberately not pulled into this wave.
They concern chord resonance, rank-one prime-depth obstruction, and chord
order rather than the dependency chain used by CBR-R18--CBR-R19 or the live
pin-perfect debt. They remain candidates for the later arithmetic-obstruction
wave, not historical omissions.

## 2. Exact Dependency Chain

```mermaid
flowchart TD
    CRF6[CRF-R6 legal bridge language] --> CRF8[CRF-R8 laminar tokens]
    CBR2[CBR-R2 canonical boundary] --> CBR4[CBR-R4 repayment and full support]
    CBR3[CBR-R3 legal layers] --> CBR5[CBR-R5 gap divisibility and packing]
    CBR4 --> CBR5
    CBR5 --> CBR7[CBR-R7 low-height quotient positivity]
    CBR5 --> CBR9[CBR-R9 span contraction]
    CBR7 --> CBR9
    RBN7[RBN-R7 Green inverse] --> CBR5
    CBR9 --> CBR13[CBR-R13 positive span-area budget]
    CBR13 --> CBR14[CBR-R14 CRT pins and restrictions]
    CBR7 --> CBR18[CBR-R18 closest-row theorem]
    CBR13 --> CBR18
    CBR14 --> CBR18
    CBR18 --> CBR19[CBR-R19 grammar and locality]
    RBN9[RBN-R9.3 Gouillon row estimate] --> CBR8[CBR-R8 row-uniform complexity]
    RBN9 --> CBR19
    CBR14 --> CBRC2[CBR-C2 exact negative boundary]
```

The pilot already admitted CBR-R2--CBR-R4 and RBN-R7. RBN-R9.3 is an
explicit imported quantitative theorem, not silently counted as a completed
wave-1 disposition. Its broader RBN family belongs to the quantitative wave.

## 3. Canonical Admissions

CRF-R6 and CRF-R8 are literal additions to IA-R2. They provide the exact
legal bridge language and its laminar interval-token decomposition; neither
requires a new canonical family.

The dependency-closed low-height chain becomes IA-R5. Its compact core is:

1. the Knight-order repayment recurrence and zero-gap divisibility;
2. low-height quotient positivity and strict factor-two ordering;
3. exact span contraction, determinant, Smith form, and adjacent pins;
4. the positive span-area budget;
5. the closest-row theorem; and
6. closest-row grammar and span locality.

This core is sufficient to expose the interface used by IA-R4 without
turning the canonical file into a copy of the CBR source.

## 4. Results Retained As Canonical Companions

- CBR-R5 retains its full norm packing, correctly sequence-quantified
  asymptotic plateau-rank obstruction, and Laurent-dependent hypothetical-
  cycle corollary. IA-R5 uses only its recurrence and gap-divisibility core.
- CBR-R6 retains the constant-coefficient Fourier energy and boundary-work
  identities. It is a live sign-changing/high-rank input, not a consequence
  of positive pin descent.
- CBR-R8 retains the explicit Gouillon-based row-uniform complexity bounds.
- CBR-R13 retains its complete rearrangement hierarchy and quantitative
  bounds beyond the exact budget stated in IA-R5.
- CBR-R14 retains its divisibility costs, neutral-segment restrictions, and
  low-height source motifs beyond the adjacent pins stated in IA-R5.
- CBR-R9 retains its exact low-height boundary normal forms, adjacent gcd
  restriction, and signed compressed closure beyond the contracted system
  stated in IA-R5.
- CBR-R18.3--CBR-R18.4 retain the quantitative baseline, divisibility-cost,
  and three-level area--pin incidence inequalities used in the closest-row
  proof.
- CBR-C2 remains a canonical negative result on its exact finite domain.

These retention decisions implement the rule that a valuable result need not
be a direct RT corollary to remain canonical.

## 5. Live-Debt Coverage And Remaining Boundary

Wave 1 supplies the exact current inputs for the signed/high-rank route
(CBR-R6), pin-perfect and local-window route (CBR-R13--CBR-R14 together with
the already admitted CBR-R16--CBR-R17), and closest-row localization
(CBR-R18--CBR-R19). It does not close any of those debts.

In particular, the wave proves no legal noncoprime completion, no universal
span--pin inequality, no pin-perfect exclusion, no row-uniform determining
radius, and no high-rank sign-control theorem. CBR-C2 proves that the former
universal strict span--pin target is false on its declared exact panel.

## 6. Verification Boundary

The accompanying focused audit checks that the dataset has exactly nineteen
unique labels, uses the allowed disposition vocabulary, resolves every source
path and heading anchor, and assigns only IA-R2 or IA-R5 as canonical
targets. Mathematical implication remains governed by the cited source
proofs and the canonical derivations, not by the structural checker.
