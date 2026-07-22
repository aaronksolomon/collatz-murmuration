# IA Canonical Results Consolidation — Pilot Crosswalk

Date: 2026-07-22

Status: active Phase A audit; proposed targets are not canonical theorems

This file is generated from [`pilot-dispositions.csv`](./pilot-dispositions.csv).
Existing results files remain the permanent theorem foundation. A proposed
target groups dependencies for audit; it does not prove equivalence or implication.

## Proposed Four-Family Spine

| Proposed target | Working title | Statement boundary |
|---|---|---|
| `IA-R1` | Cyclic transfer and obstruction | Determinant-$D$ transfer, obstruction/carry, monodromy splitting, and scalar quotients. |
| `IA-R2` | Legal source, boundary, and Green geometry | Legal bridge gauge, lifted height, canonical/sheet boundaries, nested layers, and Green pairing. |
| `IA-R3` | Integral repayment and noncoprime sheets | Green inversion, integral quotient, positive coprime representatives, and augmentation/cofactor structure. |
| `IA-R4` | Positive circuits and finite pin descent | CRT normal forms, correction circuits, positive budgets, defect blocks, and bounded descent. |

## Source-To-Canonical View

| Source result | Source | Exact status | Source scope | Disposition | Target | Relation proof/debt | Role | Notes |
|---|---|---|---|---|---|---|---|---|
| RE-R1 | [source](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r1--cyclic-obstruction-and-canonical-carry-class) | Proved | Every positive-D rooted word with 1<=u<n | Retained separate | `IA-R1` | T1 and RE-R5 identify the physical and mechanical obstruction classes on the legal-bridge overlap; Section 13 preserves the full rooted-word scope | Foundation | Bounded carry belongs to the distinguished representative |
| RE-R2 | [source](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r2--integral-splitting-of-triangular-monodromy) | Proved | Every positive-D rooted word with 1<=u<n | Retained separate | `IA-R1` | Section 13 retains filtered integral splitting as a distinct realization with the same exact vanishing criterion | Representative refinement | No transfer-circuit functor is claimed or needed |
| RE-R3 | [source](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r3--lifted-determinant-height-and-crf-r47-character) | Proved | Every legal canonical bridge; arithmetic criterion in coprime rows | Equivalent realization | `IA-R2` | RE-R3 proves h_t=r_t+uL_t and identifies the CRF-R47 Laurent character including the unit 3^(u-1) | Translation | Physical-to-Knight order and the unit factor are mandatory |
| RE-R4 | [source](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r4--exact-coprime-arithmetic-quotient-and-legal-relation-lattices) | Proved | Every coprime positive-D row | Retained separate | `IA-R1` | T7 proves the exact d=1 quotient identification; the finite-support relation lattices remain a separate refinement | Foundation | Finite relation lattices do not imply legal inverse realization |
| RE-R5 | [source](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r5--integral-odd-phase-elimination-and-weighted-green-gauge) | Proved | Every legal canonical bridge rooted at an odd step | Equivalent realization | `IA-R2` | RE-R5 proves integral gap elimination and recovers the CRF-R35 Green equation and characters | Translation | Standard and weighted lattices are abstractly isomorphic but representatives differ |
| RE-R6 | [source](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r6--master-class-level-unification-and-representative-boundary) | Proved | From RE-R1--RE-R5 and CRF-R47 | Retained separate | `IA-R1` | Section 13 preserves its explicit class-versus-representative boundary | Negative boundary | The realizations are not independent random obstructions |
| RT-R1 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#2-rt-r1--functorial-cyclic-transfer-circuit) | Proved | Every nondegenerate cyclic dyadic and ternary transfer circuit | Imported unchanged | `IA-R1` | The source already states and proves the formalism-general contraction and Smith theorem | Foundation | No legality or positivity is assumed |
| RT-R2 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#3-rt-r2--twisted-sheet-knight-intertwiner-and-cyclic-quotient) | Proved | Every positive-D row | Imported unchanged | `IA-R1` | The source is the candidate all-row transfer algebra | Foundation | The sheet basis is unimodular but boundary positivity is not preserved |
| RT-R3 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#4-rt-r3--innerouter-green-factorization) | Proved | Every positive-D row in the RT sheet ring | Imported unchanged | `IA-R3` | The source is the candidate all-row repayment algebra | Foundation | Integral divisibility is separate from legal representative properties |
| RT-R4 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#5-rt-r4--split-two-boundary-complex-and-primewise-completeness) | Proved | Every positive-D row in the RT sheet ring | Imported unchanged | `IA-R2` | T8 records exact split reconstruction and T4 proves the d=1 CBR boundary normalization | Translation | Both boundary components are signed |
| RT-R5 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#6-rt-r5--carry-completed-representative-transfer) | Proved | Legal bridges using WU-R4 and RT-R2 | Retained separate | `IA-R2` | WU-R4 is outside the pilot and remains an explicit import | Representative refinement | No sign support or locality transfer is proved |
| RT-R6 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#7-rt-r6--augmentationcofactor-and-periodic-carry-structure) | Proved | Unrestricted integral sheet vectors | Imported unchanged | `IA-R3` | The source is the candidate noncoprime augmentation and cofactor algebra | Negative boundary | Unrestricted lifts realize every cofactor class |
| RT-R7 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#8-rt-r7--finite-pinlift-descent) | Proved | Bounded nonnegative cyclic dyadic and ternary circuits | Imported unchanged | `IA-R4` | The source is the candidate algorithmic descent master | Foundation | Termination is not no-acceptance or a uniform radius theorem |
| RT-R7.7 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r77--positive-crt-normalization-and-affine-digit-conjugacy) | Proved | Strictly positive integral solutions of bounded RT-R7 circuits | Imported unchanged | `IA-R4` | Proves the positive CRT normal form and exact affine conjugacy to RT-R7's nonnegative digits | Translation | Coordinate weights and induced digit weights remain distinct |
| RT-R7.8 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r78--signed-defect-blocks-and-positive-cost-exclusion) | Proved | Strictly positive integral RT-R7 solutions with an exact positive-weight budget | Imported unchanged | `IA-R4` | Proves signed demands primitive zero-defect blocks and positive-cost exclusion | Exclusion corollary | Does not supply source-specific lower bounds on the weights |
| RT-R7.9 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r79--two-sided-window-pins-and-cap-based-uniqueness) | Proved | Every RT-R7 circuit with uniqueness under a nonnegative coordinate cap | Imported unchanged | `IA-R4` | Proves exact multi-edge elimination two-sided CRT refinement and cap-based uniqueness | Translation | Does not supply a source-specific amplitude cap or uniform radius |
| RT-R8 | [source](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#9-rt-r8--sheet-boundary-is-the-crf-block-defect-derivative) | Proved | The CRF-R48 concatenated reduced-block domain | Equivalent realization | `IA-R2` | RT-R8.1--RT-R8.2 prove the coefficient and weighted-loss derivative identities | Translation | Constant background is lost and legal sheet rigidity is open |
| CRF-R35 | [source](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r35--exact-bridge-gauge-and-green-superposition) | Proved | Every legal canonical bridge | Equivalent realization | `IA-R2` | RE-R5 derives the same fixed mechanical Green equation after the weighted gauge | Representative refinement | Laminar level sets require legality |
| CRF-R47 | [source](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r47--universal-coprime-bridge-laurent-polynomial) | Proved | Every legal canonical bridge in a coprime row | Equivalent realization | `IA-R2` | RE-R3 proves the lifted-height identity and modular character formula | Translation | Vanishing and value comparison differ by a retained unit |
| CRF-R48 | [source](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r48--noncoprime-block-loss-and-fourier-decomposition) | Proved | Concatenated endpoint-zero legal reduced bridges on a noncoprime row | Retained separate | `IA-R3` | RT-R8 identifies the cyclic derivative but not the complete legal concatenation and cofactor theorem | Representative refinement | Repeated baseline and legal block language remain visible |
| CRF-R49 | [source](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r49--identical-unit-cell-defects-over-arbitrary-repeated-backgrounds) | Proved | Legal repeated backgrounds with one identical legal unit-cell defect on a nonempty proper block subset | Retained separate | none | The exact exclusion also uses CRF-R46 outside the pilot | Exclusion corollary | No dependency-closed pilot target |
| CRF-R50 | [source](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r50--coprime-knight-order-endpoint-derivative) | Proved | Every coprime row | Corollary | `IA-R2` | T9 derives the complete endpoint formula and lossless criterion from the lifted-height character | Translation | Token count is before equal-exponent collection |
| RBN-R7 | [source](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#8-rbn-r7--exact-integral-repayment-quotient-and-content-test) | Proved | Every coprime positive-D row | Imported unchanged | `IA-R3` | The source is the candidate coprime repayment foundation | Foundation | Content depth is distinguished-root depth and not full norm depth |
| RBN-R12d | [source](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#rbn-r12d-noncoprime-operator-blocks) | Proved | Every noncoprime positive-D row | Negative boundary | `IA-R3` | T10 proves by determinant and cokernel comparison that reduced D_0 blocks omit the RT sheet cofactor | Negative boundary | This operator is not the full sheet theorem |
| CBR-R2 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r2--canonical-boundary-reconstruction-and-legality) | Proved | Legal bridges on coprime positive-D rows with 0<z<u | Retained separate | `IA-R2` | T4 and T8 prove the d=1 boundary class and wrap normalization; the legality decoder remains separate | Representative refinement | Legality valuation and primitive content are not class properties |
| CBR-R3 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r3--nested-legal-layers-coarea-and-green-pairing) | Proved | Every nonzero legal bridge under CBR-R2 hypotheses | Retained separate | `IA-R2` | Candidate legal-geometry corollaries require the CBR-R2 decoded representative | Representative refinement | Coarea laminarity and Fourier ledgers require legality |
| CBR-R4 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r4--positive-representative-and-full-support-repayment) | Proved | CBR-R2 rows; orbit claims require admissibility; full support additionally requires least period | Retained separate | `IA-R3` | The IA-R3 companion register retains CBR-R4 wholly unchanged because its positivity orbit and least-period conclusions are not abstract RT consequences | Representative refinement | Each conclusion has distinct hypotheses |
| CBR-R16.1 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r161--adjacent-crt-correction-normal-form) | Proved | Every positive integral CBR-R9 contracted system | Corollary | `IA-R4` | Direct specialization of RT-R7.7a under A_i=a_i B_i=b_i and v_i=y_i | Translation | RT-R7.7 handles zero residue classes by the full-modulus affine shift |
| CBR-R16.2 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r162--exact-self-similar-pin-lift-circuit) | Proved | Every positive integral CBR-R9 contracted system | Corollary | `IA-R4` | Direct specialization of RT-R7.7b--RT-R7.7c with the CBR cyclic orientation | Translation | The determinant remains D |
| CBR-R16.3 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r163--exact-pin-lift-budget) | Proved | Every positive integral CBR-R9 contracted system | Corollary | `IA-R4` | Apply RT-R7.7d with Phi_i=Phi_i^span G_raw=-R_L and W_i=N_i^pin Phi_i^span | Representative refinement | The coordinate weights and geometric identity are supplied by CBR-R13.5 |
| CBR-R16.4 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r164--first-lift-gap-quantization) | Proved | Every positive integral CBR-R9 contracted system | Corollary | `IA-R4` | Apply RT-R7.8d with the CBR bound W_min=18(eta-1) | Exclusion corollary | The quantitative lower bound is supplied by the CBR span weights |
| CBR-R17.1 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r171--signed-defect-demand) | Proved | Every positive integral CBR-R9 contracted system | Corollary | `IA-R4` | Direct specialization of RT-R7.8a | Exclusion corollary | Nonnegativity is essential |
| CBR-R17.2 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r172--primitive-zero-defect-block-lift) | Proved | Every proper maximal zero-defect block when the defect vector is nonzero | Corollary | `IA-R4` | Direct specialization of RT-R7.8b | Representative refinement | Proper-block and nonzero-defect hypotheses remain explicit |
| CBR-R17.3 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r173--signed-one-lift-exclusion) | Proved | Every positive integral CBR-R9 contracted system with nonzero defect | Corollary | `IA-R4` | Apply RT-R7.8c with the CBR-R16.3 exact budget and CBR block weights | Exclusion corollary | The sufficient inequality is not a necessary no-acceptance theorem |
| CBR-R17.4 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r174--pin-perfect-equivalence) | Proved | Every positive integral CBR-R9 contracted system | Corollary | `IA-R4` | Direct specialization of RT-R7.7e plus the CBR exact budget | Negative boundary | Pin-perfect acceptance is not excluded |
| CBR-R17.5 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r175--exact-multi-window-composition-and-crt-refinement) | Proved | Every CBR-R9 contracted system without positivity | Corollary | `IA-R4` | Direct specialization of RT-R7.9a--RT-R7.9b | Translation | The theorem does not require the positive CBR-R16 hypotheses |
| CBR-R17.6 | [source](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r176--bounded-window-amplitude-determination) | Proved | Every positive integral CBR-R9 contracted system | Corollary | `IA-R4` | Apply RT-R7.9c with the CBR-R13.5 amplitude cap | Exclusion corollary | No row-uniform radius follows |

## Canonical-To-Source View

### `IA-R1`

| Source result | Disposition | Dependency role | Relation proof/debt |
|---|---|---|---|
| RE-R1 | Retained separate | Foundation | T1 and RE-R5 identify the physical and mechanical obstruction classes on the legal-bridge overlap; Section 13 preserves the full rooted-word scope |
| RE-R2 | Retained separate | Representative refinement | Section 13 retains filtered integral splitting as a distinct realization with the same exact vanishing criterion |
| RE-R4 | Retained separate | Foundation | T7 proves the exact d=1 quotient identification; the finite-support relation lattices remain a separate refinement |
| RE-R6 | Retained separate | Negative boundary | Section 13 preserves its explicit class-versus-representative boundary |
| RT-R1 | Imported unchanged | Foundation | The source already states and proves the formalism-general contraction and Smith theorem |
| RT-R2 | Imported unchanged | Foundation | The source is the candidate all-row transfer algebra |

### `IA-R2`

| Source result | Disposition | Dependency role | Relation proof/debt |
|---|---|---|---|
| RE-R3 | Equivalent realization | Translation | RE-R3 proves h_t=r_t+uL_t and identifies the CRF-R47 Laurent character including the unit 3^(u-1) |
| RE-R5 | Equivalent realization | Translation | RE-R5 proves integral gap elimination and recovers the CRF-R35 Green equation and characters |
| RT-R4 | Imported unchanged | Translation | T8 records exact split reconstruction and T4 proves the d=1 CBR boundary normalization |
| RT-R5 | Retained separate | Representative refinement | WU-R4 is outside the pilot and remains an explicit import |
| RT-R8 | Equivalent realization | Translation | RT-R8.1--RT-R8.2 prove the coefficient and weighted-loss derivative identities |
| CRF-R35 | Equivalent realization | Representative refinement | RE-R5 derives the same fixed mechanical Green equation after the weighted gauge |
| CRF-R47 | Equivalent realization | Translation | RE-R3 proves the lifted-height identity and modular character formula |
| CRF-R50 | Corollary | Translation | T9 derives the complete endpoint formula and lossless criterion from the lifted-height character |
| CBR-R2 | Retained separate | Representative refinement | T4 and T8 prove the d=1 boundary class and wrap normalization; the legality decoder remains separate |
| CBR-R3 | Retained separate | Representative refinement | Candidate legal-geometry corollaries require the CBR-R2 decoded representative |

### `IA-R3`

| Source result | Disposition | Dependency role | Relation proof/debt |
|---|---|---|---|
| RT-R3 | Imported unchanged | Foundation | The source is the candidate all-row repayment algebra |
| RT-R6 | Imported unchanged | Negative boundary | The source is the candidate noncoprime augmentation and cofactor algebra |
| CRF-R48 | Retained separate | Representative refinement | RT-R8 identifies the cyclic derivative but not the complete legal concatenation and cofactor theorem |
| RBN-R7 | Imported unchanged | Foundation | The source is the candidate coprime repayment foundation |
| RBN-R12d | Negative boundary | Negative boundary | T10 proves by determinant and cokernel comparison that reduced D_0 blocks omit the RT sheet cofactor |
| CBR-R4 | Retained separate | Representative refinement | The IA-R3 companion register retains CBR-R4 wholly unchanged because its positivity orbit and least-period conclusions are not abstract RT consequences |

### `IA-R4`

| Source result | Disposition | Dependency role | Relation proof/debt |
|---|---|---|---|
| RT-R7 | Imported unchanged | Foundation | The source is the candidate algorithmic descent master |
| RT-R7.7 | Imported unchanged | Translation | Proves the positive CRT normal form and exact affine conjugacy to RT-R7's nonnegative digits |
| RT-R7.8 | Imported unchanged | Exclusion corollary | Proves signed demands primitive zero-defect blocks and positive-cost exclusion |
| RT-R7.9 | Imported unchanged | Translation | Proves exact multi-edge elimination two-sided CRT refinement and cap-based uniqueness |
| CBR-R16.1 | Corollary | Translation | Direct specialization of RT-R7.7a under A_i=a_i B_i=b_i and v_i=y_i |
| CBR-R16.2 | Corollary | Translation | Direct specialization of RT-R7.7b--RT-R7.7c with the CBR cyclic orientation |
| CBR-R16.3 | Corollary | Representative refinement | Apply RT-R7.7d with Phi_i=Phi_i^span G_raw=-R_L and W_i=N_i^pin Phi_i^span |
| CBR-R16.4 | Corollary | Exclusion corollary | Apply RT-R7.8d with the CBR bound W_min=18(eta-1) |
| CBR-R17.1 | Corollary | Exclusion corollary | Direct specialization of RT-R7.8a |
| CBR-R17.2 | Corollary | Representative refinement | Direct specialization of RT-R7.8b |
| CBR-R17.3 | Corollary | Exclusion corollary | Apply RT-R7.8c with the CBR-R16.3 exact budget and CBR block weights |
| CBR-R17.4 | Corollary | Negative boundary | Direct specialization of RT-R7.7e plus the CBR exact budget |
| CBR-R17.5 | Corollary | Translation | Direct specialization of RT-R7.9a--RT-R7.9b |
| CBR-R17.6 | Corollary | Exclusion corollary | Apply RT-R7.9c with the CBR-R13.5 amplitude cap |

### No proposed target

| Source result | Disposition | Dependency role | Relation proof/debt |
|---|---|---|---|
| CRF-R49 | Retained separate | Exclusion corollary | The exact exclusion also uses CRF-R46 outside the pilot |

## Coverage

The authoritative dataset contains `37` unique stable pilot labels.
The generator validates exact pilot coverage, source-path existence, source-label
resolution, disposition vocabulary, and target vocabulary before writing this file.
