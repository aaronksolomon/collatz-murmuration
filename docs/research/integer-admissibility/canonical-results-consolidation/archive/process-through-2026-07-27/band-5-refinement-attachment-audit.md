# IA Independent Results — Band 5 Refinement Attachment Audit

Date: 2026-07-24

Status: complete; thirty-seven scheduled results and the deferred RBN-R12c placement resolved; thirteen results attach to IA-R2, IA-R5, or IA-R6 across the full Band 5 disposition; twenty-five results form three new top-level families; no theorem is removed by full-statement subsumption

Band 5 reviews four parallel lanes: low-height span and pin geometry, complexity and exclusion arithmetic, mixed-radix $\rho$-cylinder and Christoffel geometry, and Sturmian determinant geometry. The lanes share prerequisites but not a common theorem object. This audit therefore tests each source result against the existing canonical masters and allows the four organization bins to split where their objects diverge.

RBN-R12c was already counted as an addressable Band 3 result but had no final family placement. It is included in the disposition below without being counted a second time in the 117-result queue.

## Low-Height Span And Pin Geometry

| Result | Surviving content | Decision |
|---|---|---|
| CBR-R9 | Low-height boundary alphabets, exact integral reconstruction, gcd pins, and signed compressed closure. | Retain as an addressable IA-R5 decimal result. |
| CBR-R13 | Exact span area together with rearrangement, layer-area, and amplitude-free lower bounds. | Retain as an addressable IA-R5 decimal result. |
| CBR-R14 | CRT amplitude floors, unit-transition classification, divisibility pins, and neutral-segment restrictions. | Retain as an addressable IA-R5 decimal result. |
| CBR-R18.3 | Baseline span and coefficient-divisibility cost for height two. | Retain as an addressable IA-R5 decimal result. |
| CBR-R18.4 | Three-level area–pin incidence inequality for height two. | Retain as an addressable IA-R5 decimal result. |

IA-R5 already states the contracted circuit, Smith form, mixed-radix pins, exact positive span-area budget, closest-row theorem, and locality bounds. It does not state CBR-R9's source alphabets and converse reconstruction, CBR-R13's rearrangement hierarchy, CBR-R14's local amplitude and neutral-segment classifications, or the two quantitative height-two lemmas used in its proof. Those five theorems remain cleanly addressable under IA-R5; importing a result in a proof is not full-statement subsumption.

## Complexity And Exclusion Arithmetic

The original nine-result lane splits into three logical homes.

### Prime-local norm structure

| Result | Decision |
|---|---|
| RBN-R3 | Retain under IA-R6: distinguished-branch intersection multiplicity and diagonal/off-diagonal resultant depths exceed the contracted Knight-depth theorem. |
| RBN-R5 | Retain under IA-R6: the all-prime common-factor split and tame off-diagonal degree budget are separate norm structure. |
| RBN-R6 | Retain under IA-R6: the forced linear factor and row-gate vacuity are an independently citable negative boundary. |

IA-R6 supplies the contracted prime-depth obstruction and finite-field chord order, but it does not recover the two full resultant decompositions or the failure boundary for unmodified least-factor row gates. Expanding IA-R6 to absorb those statements would conflate contracted repayment depth with global resultant geometry.

### Singleton representative geometry

| Result | Decision |
|---|---|
| CRF-R12 | Retain under IA-R2: every legal singleton is primitive. |
| CRF-R13 | Retain under IA-R2: all maximum roots remain singletons and the canonical phase is unique. |

These are legal-representative results. Neither follows from IA-R2's bridge reconstruction or rooted-loss formula, and neither belongs to the analytic sparse-complexity family merely because singleton exclusions use it downstream.

### New boundary-complexity and exclusion family

| Result | Surviving content | Decision |
|---|---|---|
| RBN-R8 | Sparse repayment-span and denominator obstruction under coefficientwise unit hypotheses. | Admit as the foundation of a new top-level family. |
| RBN-R9 | Explicit Laurent/Gouillon row-uniform sparse-circuit inequality. | Retain as an addressable member of that family. |
| CBR-R8 | Unit-free support/height complexity for least-period legal bridges. | Retain as the complementary addressable lane. |
| RBN-R11 | Endpoint compression, exact jump valuations, and conditional sparse cost. | Retain as an addressable member. |
| RBN-R12c | Exact all-row cyclotomic exclusion of the legal $J=\{1,3\}$ cap. | Resolve the Band 3 deferral here as an exceptional addressable exclusion. |

This family is not an expansion of IA-R5. RBN-R8, RBN-R9, and RBN-R11 have general sparse-boundary scope beyond height two, while CBR-R8 deliberately removes the coefficientwise-unit premise and has general bridge height. RBN-R12c uses an exact cyclotomic resultant rather than an asymptotic complexity bound, but its conclusion is a fully resolved exceptional cap exclusion and belongs as a separately addressable exclusion member rather than in repayment representation.

The manuscript-added RBN-R8.6 and RBN-R9.5 remain direct corollaries of RBN-R8 and RBN-R9 respectively and need no independent canonical codes. They will map directly to those family members in the final crosswalk.

## Mixed-Radix $\rho$-Cylinder And Christoffel Geometry

Three rooted-loss results attach to IA-R2:

| Result | Decision |
|---|---|
| CRF-R16 | Retain under IA-R2 as the universal first-defect valuation. |
| CRF-R17 | Retain under IA-R2 as exact arithmetic-band selection and mechanical prefix pinning. |
| CRF-R32 | Retain under IA-R2 as the conditional cycle-facing weighted-support budget. |

CRF-R16 is broader than the cylinder chain because it requires only a nonzero legal maximum-rooted bridge. CRF-R17 converts it into band and prefix information, while CRF-R32 is a basin-conditional consequence of rooted loss. Keeping these results under IA-R2 prevents the cylinder family from becoming a miscellaneous collection of every theorem later used by a cylinder argument.

The remaining twelve results define a distinct mixed-radix address algebra and its Christoffel residual chain:

| Subfamily | Results | Retained content |
|---|---|---|
| Contact completion | CRF-R18, CRF-R19 | Unique completing prefix, cut-local valuation, and support reduction. |
| Dual address | CRF-R20, CRF-R22, CRF-R23 | Binary entrance/ternary endpoint addresses, exact zero-carry singleton, and direct-recurrence precision boundary. |
| Composition | CRF-R24, CRF-R26 | General cylinder-pair composition and cross-determinant prefix completion. |
| Christoffel residual | CRF-R28–CRF-R31, CRF-R33 | Ordered cross-determinant recurrence, conditional favorable-node exclusion, its standard-pair coverage boundary, residual confinement, and residual divisibility/sign. |

These twelve results form a new top-level $\rho$-cylinder/Christoffel family. CRF-R18 is cut-specific while CRF-R24 is a general word-address composition law, so neither subsumes the other. CRF-R29 and CRF-R30 must both remain: the first is a valid conditional exclusion, while the second proves that its stated favorable criterion has no coverage on the neighboring standard-pair grammar. CRF-R31 and CRF-R33 sharpen the surviving residual but do not prove a global exclusion.

## Sturmian Determinant Geometry

| Result | Surviving content | Decision |
|---|---|---|
| L1-R1 | Rotation coding and connected finite-word cylinders. | Admit as the foundation of a new top-level family. |
| L1-R3 | Main radius-three cylinder and intrinsic determinant defect. | Retain as an addressable family member. |
| L1-R4 | Complete adjacent three-word wall partition. | Retain as an addressable family member. |
| L1-R7 | Determinant perturbation and no-wrap survival. | Retain as an addressable family member. |
| L1-R9 | Same-cylinder and CF-small arrival thresholds. | Retain as an addressable family member. |
| L1-R10 | CF-small bounded-defect and Diophantine-ray classification. | Retain as an addressable family member. |
| L1-R11 | Exact dominant-endpoint slack reduction. | Retain as an addressable conditional-interface member. |
| L1-R12 | Parent-anchor transport factorization. | Retain as an addressable family member. |

This is not the same determinant as the CRF Christoffel fixed-point cross determinant. The Layer 1 invariant is the slope defect $Jn-Pu$ attached to a Sturmian local-word cylinder; the CRF invariant compares affine fixed-point numerators under word concatenation. Their hypotheses, coordinates, and downstream uses differ, so merging them would be collation rather than consolidation.

L1-R11 remains a proved algebraic reduction with its open endpoint-dominance premise explicit. It does not promote that premise or any Layer 2 conjecture.

## Dependency Shape

```mermaid
flowchart TD
    A[IA-R2 legal representatives and rooted loss]
    B[IA-R5 low-height span circuits]
    C[IA-R6 prime-depth arithmetic]
    D[Boundary complexity and exclusion]
    E[Mixed-radix rho cylinders]
    F[Sturmian determinant geometry]

    A --> B
    A --> D
    B --> D
    A --> E
    A --> F
    C --> D
```

The arrows identify prerequisite direction only. They do not assert theorem subsumption, and the three new families remain mutually distinct.

## Reciprocal-Minimality Decision

Band 5 removes no theorem from the independent-code queue. Five low-height results attach to IA-R5, three prime-local results attach to IA-R6, five singleton/rooted-loss results attach to IA-R2, and twenty-five results populate three genuinely distinct new top-level families. RBN-R12c is one of those twenty-five placements; its already-counted address is now resolved in the boundary-complexity/exclusion family.

After Bands 1–5, six of the first 71 audited candidates have left the independent-code queue, 65 remain addressable, and 46 members of the initial 117-result queue remain unaudited.
