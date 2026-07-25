# IA Canonical Provenance And Crosswalk

Date: 2026-07-24

Status: generated crosswalk through Wave 29 plus both 2026-07-24 source deltas; theoretical survey complete

This file is generated from every authoritative `*dispositions.csv` file in
`canonical-results-consolidation/`. It owns promotion history, source-to-IA
relations, retained-result coding decisions, and historical-reference routing.
The canonical results file contains mathematical statements and proofs, not
this provenance narrative.

## Promotion Rule

A verified result retained for live mathematical use receives a stable
`IA-R*` code unless its complete statement is an absorbed equivalent or a
proved corollary of another canonical IA result. Imported foundations remain
named proof dependencies. A result deliberately removed from the live
canonical set is listed in `../ia-historical-result-reference.md` under its
historical source code.

Codes not already admitted are assigned only after the complete theoretical
map is clustered by semantic family and ordered by dependency. Until then,
`current_target` may contain an unnumbered `family:*` association rather than
a reserved result number.

## Coverage Summary

| Promotion class | Count |
|---|---:|
| absorbed | 8 |
| conjecture registry | 3 |
| corollary | 154 |
| historical reference | 13 |
| imported dependency | 16 |
| independent IA code required | 117 |

## Source-To-Canonical View

| Source | Wave | Exact status | Scope | Disposition | Promotion class | Current target | Relation proof |
|---|---|---|---|---|---|---|---|
| [AB-R1](../../../../docs/research/ab-minimax/ab-minimax-results.md#ab-r1--minima-occur-at-01-boundaries) | wave-9 | Proved | Every positive rational cyclic profile | Corollary | corollary | `family:affine-cycle-foundations` | The accelerated branch inequalities applied to the positive CC-R3 cyclic profile force minima to 01 boundaries and maxima to 10 boundaries |
| [AB-R2](../../../../docs/research/ab-minimax/ab-minimax-results.md#ab-r2--zero-defect-ascent) | wave-9 | Proved | Positive-D rows in the AB strip v<=u<2v containing a zero-run of length at least two | Corollary | corollary | `family:rank-zero-singleton-exclusion` | The explicit same-multiplier local replacements strictly raise the entrance fixed point and all unaffected boundaries; this is a subordinate ascent lemma in the AB-R8 proof |
| [AB-R3](../../../../docs/research/ab-minimax/ab-minimax-results.md#ab-r3--long-one-run-ascent-after-zero-cleanup) | wave-9 | Proved | Positive-D AB-strip rows with every zero-run of length one and some one-run of length at least three | Corollary | corollary | `family:rank-zero-singleton-exclusion` | The displayed forward one-bit transfer preserves counts and multiplier while strictly raising the local and complementary floors; this is a subordinate AB-R8 ascent lemma |
| [AB-R4](../../../../docs/research/ab-minimax/ab-minimax-results.md#ab-r4--reduction-of-every-row-maximizer-to-ab) | wave-9 | Proved from AB-R2--AB-R3 | Every floor maximizer in the positive-D strip v<=u<2v | Corollary | corollary | `family:rank-zero-singleton-exclusion` | Iterating AB-R2 and AB-R3 leaves only forced counts of 10 and 110 blocks; AB-R8 then applies the inner mechanical minimax |
| [AB-R5](../../../../docs/research/ab-minimax/ab-minimax-results.md#ab-r5--ceiling-root-lemma) | wave-5 | Proved | Every row maximizer in the AB minimax domain | Imported unchanged | imported dependency | `family:rank-zero-singleton-exclusion` | AB-R5 supplies the ceiling root used by the mechanical equality chain |
| [AB-R6](../../../../docs/research/ab-minimax/ab-minimax-results.md#ab-r6--mechanical-equality-profile) | wave-5 | Proved | AB-minimax ceiling-root equality domain | Imported unchanged | imported dependency | `family:rank-zero-singleton-exclusion` | AB-R6 identifies the mechanical equality profile used by CRF-F5 |
| [AB-R7](../../../../docs/research/ab-minimax/ab-minimax-results.md#ab-r7--sharp-inner-ab-minimax) | wave-5 | Proved | Sharp inner AB minimax domain | Imported unchanged | imported dependency | `family:rank-zero-singleton-exclusion` | AB-R7 supplies the sharp minimax inequality behind the floor foundation |
| [AB-R8](../../../../docs/research/ab-minimax/ab-minimax-results.md#ab-r8--ab-minimax-theorem) | wave-5 | Proved | Every positive-denominator row in the AB minimax theorem | Imported unchanged | imported dependency | `family:rank-zero-singleton-exclusion` | AB-R8 supplies the row floor used by CRF-F5 and the finite-front chain |
| [CB-R1](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r1--strict-monotonicity-in-one-count) | wave-10 | Proved | Fixed n>=2 and positive-D rows 1<=u'<u<=floor(n/log_2 3) | Retained separate | independent IA code required | `family:row-arithmetic-finite-bounds` | Changing a zero bit to one strictly increases every numerator while decreasing the positive denominator, so the row-maximal floor strictly increases with u |
| [CB-R10](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r10--simonsde-weger-unconditional-cycle-length-bound) | wave-10 | Imported proved | Every nontrivial positive integer Collatz cycle | Retained separate | independent IA code required | `family:external-cycle-length-bounds` | Simons and de Weger's linear-forms argument gives total parity length greater than 17087915 independently of AB minimax and verified-basin computation |
| [CB-R11](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r11--hercherbarina-combined-lower-bound) | wave-10 | Imported proved theorem combined with imported exact verification | Every nontrivial positive integer cycle under Hercher's verification premise supplied by Barina below 2^71 | Retained separate | independent IA code required | `family:external-cycle-length-bounds` | Hercher forces more than 1.375e11 odd members from the verified range; D>0 converts this to total length greater than 2.179e11 |
| [CB-R2](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r2--top-row-ab-strip-placement) | wave-10 | Proved | Every top positive row u(n) with n>=4 | Corollary | corollary | `family:row-arithmetic-finite-bounds` | Elementary bounds on log_2 3 place u(n) in the exact AB minimax strip |
| [CB-R3](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r3--direct-ab-envelope) | wave-10 | Proved | Every positive-D AB-strip row with 3/2<n/u<2 | Retained separate | independent IA code required | `family:row-arithmetic-finite-bounds` | The lower-mechanical rooted numerator is bounded by a geometric series and AB-R8 transfers that bound to the row-maximal cyclic floor |
| [CB-R4](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r4--one-sided-best-approximation-reduction) | wave-10 | Imported classical theorem with repository application | Rationals p/q>log_2 3 with q<=U and all top-row ratios n/u(n) for n<=N | Corollary | corollary | `family:row-arithmetic-finite-bounds` | The classical upper convergent/semiconvergent theorem reduces the minimum positive gap to the last admissible upper approximant; CB-R5 supplies the exact instance |
| [CB-R5](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r5--exact-approximant-certificate) | wave-10 | Computer-assisted proved by exact rational arithmetic | The declared N=114208327603, U=floor(N/log_2 3), and 40-term rational log enclosures | Retained separate | independent IA code required | `family:row-arithmetic-finite-bounds` | Exact atanh-series intervals certify U, the continued-fraction prefix, P/Q, and the next upper semiconvergent denominator |
| [CB-R6](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r6--certified-threshold-inequality) | wave-10 | Computer-assisted proved by exact rational arithmetic | Every top row with 4<=n<=114208327603 | Retained separate | independent IA code required | `family:row-arithmetic-finite-bounds` | CB-R3 plus the CB-R4--CB-R5 exact one-sided gap and rational log lower enclosure prove M(n,u(n))<2^71 |
| [CB-R7](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r7--finite-row-floor-bound) | wave-10 | Computer-assisted proved | Every top positive row with 2<=n<=114208327603 | Retained separate | independent IA code required | `family:row-arithmetic-finite-bounds` | CB-R2--CB-R6 handle n>=4 and direct exact values handle n=2,3, giving the unconditional finite row-floor theorem |
| [CB-R8](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r8--finite-positive-cycle-exclusion) | wave-5 | Proved conditional on the imported 2^71 verified basin | Positive integer cycles with parity length n<=114208327603 | Imported unchanged | imported dependency | `family:rank-zero-singleton-exclusion` | CB-R8 discharges the finite n<3423 front used by CRF-R44 |
| [CB-R9](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cb-r9--exact-endpoint-of-the-present-direct-envelope-certificate) | wave-10 | Computer-assisted proved by exact rational arithmetic | The CB-R3 direct-envelope certificate at the 2^71 basin threshold | Negative boundary | independent IA code required | `family:row-arithmetic-finite-bounds` | The next upper semiconvergent begins at N+1 and the exact threshold quantity falls below one, proving the present certificate cannot extend farther |
| [CBR-C1](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-c1--exact-maximum-root-census-through-n22) | wave-7 | Computer-assisted proved on the displayed finite domain | Every maximum-walk root in 3<=n<=22, z<=u<2z, gcd(n,u)=1, and D>1; 72168 nonzero legal roots | Historical or diagnostic only | historical reference | none | Exact integer census verifies reconstruction and repayment equivalence but has no nonzero admissible record, so its admissibility implications receive no nonvacuous test |
| [CBR-C2](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-c2--exact-counterexamples-to-the-universal-spanpin-target) | wave-1 | Computer-assisted proved on the declared CBR-E2 sampled domain | Exactly 5874 positive rational-repayment residuals from the two deterministic CBR-E2 panels; exact checker and artifacts declared in source | Negative boundary | independent IA code required | `IA-R5` | IA-R5 canonical boundary records that the universal strict span-pin implication is false on the exact declared finite domain |
| [CBR-R1](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r1--singleton-counterfamily-to-the-universal-loss-bounds) | wave-19 | Proved | Every member u>=4 of the displayed coprime positive-D legal singleton family | Negative boundary | independent IA code required | `family:architectural-negative-boundaries` | The explicit legal singleton family has exact rooted loss, zero rotation loss, fixed low complexity, and normalized loss ratios tending to zero, disproving both proposed universal all-legal lower bounds |
| [CBR-R10](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r10--knight-chord-determinants-and-prime-resonance) | wave-2 | Proved for every coprime positive-D CBR row | Every coprime positive-D CBR row | Corollary | corollary | `IA-R6` | IA-R6.1--IA-R6.4 reproduce the exact chord determinant factorization and full prime-power resonance restriction |
| [CBR-R11](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r11--rational-chord-blocks-and-all-chord-octave-discrepancy) | wave-2 | Proved for every legal CBR bridge with coefficientwise positive rational boundary repayment | Legal CBR bridges with coefficientwise positive rational boundary repayment; odd-integrality additionally assumes integer admissibility | Corollary | corollary | `IA-R6` | IA-R6.5--IA-R6.9 retain the rational inverse-boundary orbit exact chord-block identities and all-chord discrepancy bounds |
| [CBR-R12](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r12--rank-one-span-obstruction-and-partial-depth-rigidity) | wave-2 | Proved for every CBR-R9 contracted system with no boundary-admissibility assumption | Every CBR-R9 contracted system | Corollary | corollary | `IA-R6` | IA-R6.10--IA-R6.14 retain rank-one modular kernels distinguished-depth rigidity and the scalar integrality obstruction |
| [CBR-R13](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r13--exact-positive-span-area-identity-and-rearrangement-bound) | wave-1 | Proved with positivity and integrality refinements | Coefficientwise positive rational repayment; integral rearrangement bounds require positive integral repayment | Retained separate | independent IA code required | `IA-R5` | IA-R5.4 retains the exact span-area budget used by IA-R4 and closest-row localization; the full rearrangement hierarchy remains canonical in CBR-R13 |
| [CBR-R14](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r14--crt-amplitude-pins-and-neutral-segment-restrictions) | wave-1 | Proved for every positive integral CBR-R9 contracted system with low-height alphabet refinements | Positive integral CBR-R9 contracted systems | Retained separate | independent IA code required | `IA-R5` | IA-R5.4 records the adjacent CRT pins; divisibility costs neutral-segment restrictions and low-height motifs remain canonical in CBR-R14 |
| [CBR-R15](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r15--exact-chord-order-and-low-cardinality-coset-criteria) | wave-2 | Proved for every coprime positive-D CBR row and every prime p dividing D | Every coprime positive-D CBR row and every prime p dividing D | Corollary | corollary | `IA-R6` | IA-R6.15--IA-R6.19 retain exact Knight subgroup order p-adic resonance depth and one-chord and two-chord coset criteria |
| [CBR-R16.1](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r161--adjacent-crt-correction-normal-form) | pilot | Proved | Every positive integral CBR-R9 contracted system | Corollary | corollary | `IA-R4` | Direct specialization of RT-R7.7a under A_i=a_i B_i=b_i and v_i=y_i |
| [CBR-R16.2](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r162--exact-self-similar-pin-lift-circuit) | pilot | Proved | Every positive integral CBR-R9 contracted system | Corollary | corollary | `IA-R4` | Direct specialization of RT-R7.7b--RT-R7.7c with the CBR cyclic orientation |
| [CBR-R16.3](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r163--exact-pin-lift-budget) | pilot | Proved | Every positive integral CBR-R9 contracted system | Corollary | corollary | `IA-R4` | Apply RT-R7.7d with Phi_i=Phi_i^span G_raw=-R_L and W_i=N_i^pin Phi_i^span |
| [CBR-R16.4](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r164--first-lift-gap-quantization) | pilot | Proved | Every positive integral CBR-R9 contracted system | Corollary | corollary | `IA-R4` | Apply RT-R7.8d with the CBR bound W_min=18(eta-1) |
| [CBR-R17.1](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r171--signed-defect-demand) | pilot | Proved | Every positive integral CBR-R9 contracted system | Corollary | corollary | `IA-R4` | Direct specialization of RT-R7.8a |
| [CBR-R17.2](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r172--primitive-zero-defect-block-lift) | pilot | Proved | Every proper maximal zero-defect block when the defect vector is nonzero | Corollary | corollary | `IA-R4` | Direct specialization of RT-R7.8b |
| [CBR-R17.3](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r173--signed-one-lift-exclusion) | pilot | Proved | Every positive integral CBR-R9 contracted system with nonzero defect | Corollary | corollary | `IA-R4` | Apply RT-R7.8c with the CBR-R16.3 exact budget and CBR block weights |
| [CBR-R17.4](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r174--pin-perfect-equivalence) | pilot | Proved | Every positive integral CBR-R9 contracted system | Corollary | corollary | `IA-R4` | Direct specialization of RT-R7.7e plus the CBR exact budget |
| [CBR-R17.5](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r175--exact-multi-window-composition-and-crt-refinement) | pilot | Proved | Every CBR-R9 contracted system without positivity | Corollary | corollary | `IA-R4` | Direct specialization of RT-R7.9a--RT-R7.9b |
| [CBR-R17.6](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r176--bounded-window-amplitude-determination) | pilot | Proved | Every positive integral CBR-R9 contracted system | Corollary | corollary | `IA-R4` | Apply RT-R7.9c with the CBR-R13.5 amplitude cap |
| [CBR-R18.1](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r181--repayment-mass-coordinate-floor) | wave-1 | Proved under the CBR-R18 family hypotheses | Coprime, least-period, integer-admissible, nonzero legal CBR-R2 bridge with M<=2 | Corollary | corollary | `IA-R5` | IA-R5.8 is the exact repayment-mass and minimum-coordinate floor |
| [CBR-R18.2](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r182--height-one-closest-row-bound) | wave-1 | Proved under the CBR-R18 family hypotheses with M=1 | CBR-R18 hypotheses with M=1 | Corollary | corollary | `IA-R5` | The IA-R5 proof records the same torus-closure bound epsilon<=u log_2(1+2/(3u))<2/(3 log 2) |
| [CBR-R18.3](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r183--baseline-span-and-divisibility-cost) | wave-1 | Proved under the CBR-R18 family hypotheses with M=2 | CBR-R18 hypotheses with M=2 | Retained separate | independent IA code required | `IA-R5` | IA-R5.7 and IA-R5.6 supply its two inputs but the explicit baseline and E_2 E_3 cost inequalities remain canonical in CBR-R18.3 |
| [CBR-R18.4](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r184--three-level-areapin-incidence) | wave-1 | Proved under the CBR-R18 family hypotheses with M=2 | CBR-R18 hypotheses with M=2 | Retained separate | independent IA code required | `IA-R5` | The IA-R5 proof imports the exact three-level incidence inequality while its transition-count statement remains canonical in CBR-R18.4 |
| [CBR-R18.5](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r185--low-height-closest-row-theorem) | wave-1 | Proved under the full CBR-R18 family hypotheses | Coprime, least-period, integer-admissible, nonzero legal CBR-R2 bridge with M<=2 | Corollary | corollary | `IA-R5` | IA-R5.9 is the exact closest-row conclusion |
| [CBR-R19.1](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r191--closest-row-short-mechanical-grammar) | wave-1 | Proved under CBR-R18.5 for u>=67 | CBR-R18.5 closest row with u>=67 | Corollary | corollary | `IA-R5` | The grammar statement following IA-R5.9 records the same forbidden factors |
| [CBR-R19.2](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r192--individual-span-and-amplitude-bounds) | wave-1 | Proved under CBR-R18.5 | Every CBR-R18.5 closest row | Corollary | corollary | `IA-R5` | IA-R5.10 records the individual span bound and positive amplitude cap |
| [CBR-R19.3](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r193--nonconvergent-closest-row-locality) | wave-1 | Proved under CBR-R18.5 off the continued-fraction convergents | CBR-R18.5 closest row whose reduced n/u is not a convergent of log_2 3 | Corollary | corollary | `IA-R5` | IA-R5.11 records the same eta and individual-span bounds |
| [CBR-R19.4](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r194--all-row-gouillon-span-locality) | wave-1 | Proved under CBR-R18.5 using RBN-R9.3 | Every CBR-R18.5 closest row including upper convergents | Corollary | corollary | `IA-R5` | IA-R5.12 records the same Gouillon-dependent eta and span bounds |
| [CBR-R2](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r2--canonical-boundary-reconstruction-and-legality) | pilot | Proved | Legal bridges on coprime positive-D rows with 0<z<u | Retained separate | independent IA code required | `IA-R2` | T4 and T8 prove the d=1 boundary class and wrap normalization; the legality decoder remains separate |
| [CBR-R3](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r3--nested-legal-layers-coarea-and-green-pairing) | pilot | Proved | Every nonzero legal bridge under CBR-R2 hypotheses | Retained separate | independent IA code required | `IA-R2` | Candidate legal-geometry corollaries require the CBR-R2 decoded representative |
| [CBR-R4](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r4--positive-representative-and-full-support-repayment) | pilot | Proved | CBR-R2 rows; orbit claims require admissibility; full support additionally requires least period | Retained separate | independent IA code required | `IA-R3` | The IA-R3 companion register retains CBR-R4 wholly unchanged because its positivity orbit and least-period conclusions are not abstract RT consequences |
| [CBR-R5](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r5--all-gap-packing-and-plateau-rank-obstruction) | wave-1 | Proved internally through CBR-R5.6 with Laurent-dependent cycle corollary CBR-R5.7 | Least-period, integer-admissible, nonzero legal bridges on coprime positive-D CBR-R2 rows; CBR-R5.6 applies to sequences with u_j tending to infinity and the displayed delta hypothesis; CBR-R5.7 assumes hypothetical cycles and imports Laurent | Retained separate | independent IA code required | `IA-R5` | IA-R5.1 retains the recurrence and gap divisibility used downstream; the full norm packing, correctly sequence-quantified plateau-rank bound, and Laurent-dependent cycle corollary remain canonical in CBR-R5 |
| [CBR-R6](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r6--constant-coefficient-repayment-energy) | wave-1 | Proved for every integer-admissible canonical boundary polynomial under the CBR-R2 row hypotheses | Integer-admissible canonical boundaries on coprime positive-D CBR-R2 rows | Retained separate | independent IA code required | `IA-R5` | The weighted Fourier energy and boundary-work identities use a distinct analytic mechanism and are retained as a canonical companion |
| [CBR-R7](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r7--low-height-positive-quotient-and-strict-factor-two-ordering) | wave-1 | Proved for least-period integer-admissible legal bridges under the CBR-R2 row hypotheses | Least-period, integer-admissible, nonzero legal bridges on coprime positive-D CBR-R2 rows; low-height conclusion when M<=2 | Corollary | corollary | `IA-R5` | IA-R5.2 derives quotient positivity from full support and the CBR-R5 recurrence and records the equivalent strict factor-two ordering |
| [CBR-R8](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r8--unit-free-row-uniform-boundary-complexity) | wave-1 | Proved under the CBR-R2 hypotheses using Gouillon RBN-R9.3 | Least-period, integer-admissible, nonzero legal bridges on coprime positive-D CBR-R2 rows | Retained separate | independent IA code required | `IA-R5` | The row-uniform complexity theorem remains a canonical quantitative companion with its imported Gouillon constant |
| [CBR-R9](../../../../docs/research/integer-admissibility/central-bridge/central-bridge-results.md#cbr-r9--low-height-normal-forms-and-exact-span-contraction) | wave-1 | Proved under the displayed CBR-R2 hypotheses with admissibility and least-period refinements | Nonzero legal CBR-R2 bridge; integral contraction assumes boundary admissibility; positive amplitudes assume least period and M<=2 | Retained separate | independent IA code required | `IA-R5` | IA-R5.4--IA-R5.6 retain the contracted circuit determinant Smith form and pins; the exact low-height normal forms gcd restriction and signed closure remain canonical in CBR-R9 |
| [CC-R1](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r1--exact-affine-composition) | wave-8 | Proved | Every finite binary parity word | Retained separate | independent IA code required | `family:affine-cycle-foundations` | Direct branch composition gives the exact numerator formula and supplies the common scalar coordinate for all later cycle criteria |
| [CC-R10](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r10--effective-denominator-lower-bound) | wave-8 | Imported proved using Baker theorem | All n>=2 and every integer u | Historical or diagnostic only | historical reference | none | The effective polynomial-loss denominator bound is superseded on the live positive-D IA domain by the explicit CC-R11 bound already imported in Wave 5 |
| [CC-R11](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r11--explicit-two-log-denominator-lower-bound) | wave-5 | Imported proved | Positive integers n u with n log 2-u log 3>0 | Imported unchanged | imported dependency | `family:rank-zero-singleton-exclusion` | CC-R11 gives D>10^-3 n^-13.3 2^n for the asymptotic resultant comparison |
| [CC-R2](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r2--adjacent-root-recurrence) | wave-8 | Proved | Every cyclic binary parity word | Corollary | corollary | `family:affine-cycle-foundations` | Rotating the CC-R1 affine fixed-point equation by one branch gives 2 rho_{j+1}=3^{w_j}rho_j+w_jD |
| [CC-R3](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r3--unique-rational-cycle-for-every-parity-vector) | wave-8 | Imported proved; also elementary from CC-R1 | Every nonempty binary parity word | Retained separate | independent IA code required | `family:affine-cycle-foundations` | CC-R1 makes T_w affine with multiplier 3^u/2^n !=1, yielding the unique fixed coordinate and all rotations |
| [CC-R4](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r4--reduced-denominator) | wave-8 | Imported proved; elementary from CC-R3 | Every rooted coordinate of the CC-R3 rational cycle | Corollary | corollary | `family:affine-cycle-foundations` | Reducing rho_j/D gives the exact denominator \|D\|/gcd(\|D\|,rho_j) and the integral-root criterion |
| [CC-R5](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r5--one-root-integer-cycle-criterion) | wave-8 | Proved from CC-R2--CC-R4; equivalent to Lagarias criterion | Every nonempty binary parity word | Retained separate | independent IA code required | `family:affine-cycle-foundations` | CC-R4 gives one-root integrality; CC-R2 propagates divisibility and the divided recurrence enforces the prescribed parities |
| [CC-R6](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r6--sign-and-the-positive-denominator-condition) | wave-8 | Proved | Every nonzero binary word | Corollary | corollary | `family:affine-cycle-foundations` | Positivity of every CC-R1 numerator makes the rational profile sign equal to the sign of D |
| [CC-R7](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r7--repetition-does-not-create-a-new-primitive-cycle) | wave-8 | Proved | Every repeated binary word q^k | Corollary | corollary | `family:affine-cycle-foundations` | CC-R3 uniqueness makes the fixed profile of T_q^k equal the repeated profile of T_q |
| [CC-R7a](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r7a--cycle-relevant-strip) | delta-2026-07-24 | Proved from CC-R3 and CC-R6 | Every nontrivial positive cycle written with least period n | Corollary | corollary | `family:affine-cycle-foundations` | CC-R6 gives D>0 and hence n>u log_2 3>u; multiplying the strict odd-to-odd inequalities 2^(gamma_t+1)y_(t+1)<4y_t gives n<2u |
| [CC-R7b](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r7b--odd-coordinate-least-period-criterion) | delta-2026-07-24 | Proved | Every positive integral cyclic profile with at least one odd coordinate | Corollary | corollary | `family:affine-cycle-foundations` | Determinism makes a repeated coordinate a shorter return; conversely any shorter period contains an odd coordinate that repeats in the length-n representation |
| [CC-R8](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r8--cyclic-linear-system-formulation) | wave-8 | Proved | Every nonempty binary parity word | Corollary | corollary | `family:affine-cycle-foundations` | The branch recurrences form the displayed cyclic system; its determinant is the affine denominator and CC-R5 is its integral-solvability criterion |
| [CC-R9](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#cc-r9--irreducible-rational-cycle-count) | wave-8 | Imported proved | Primitive binary parity necklaces of length n | Historical or diagnostic only | historical reference | none | Möbius inversion counts primitive rational parity necklaces but supplies no integer-admissibility restriction or live theorem dependency |
| [CG-R1](../../../../docs/research/integer-admissibility/wall-unification/closure-gap-results.md#r1--finite-parity-cylinder-theorem) | wave-19 | Proved | Every finite rooted binary parity word | Corollary | corollary | `family:parity-cylinder-shadow` | This is exactly the existence-and-uniqueness component of SP-R1's one-bit parity-cylinder lifting theorem |
| [CG-R2](../../../../docs/research/integer-admissibility/wall-unification/closure-gap-results.md#r2--one-step-modulus-loss-identity) | wave-19 | Proved | Every phase of every cyclic binary word with canonical least rotation residues | Corollary | corollary | `family:canonical-carry-cocycle` | Applying the first affine branch to the parity cylinder and invoking CG-R1 at length n-1 gives the next residue modulo 2^{n-1}; this is the congruence underlying RE-R1's canonical carry representative |
| [CG-R3](../../../../docs/research/integer-admissibility/wall-unification/closure-gap-results.md#r3--carry-alphabet) | wave-19 | Proved | Every phase of every cyclic binary word with least residues in [0 2^n) | Corollary | corollary | `family:canonical-carry-cocycle` | CG-R2 plus the exact branch-image and least-residue ranges leaves precisely the displayed finite carry alphabets; it specializes RE-R1's bounded canonical carry representative |
| [CG-R4](../../../../docs/research/integer-admissibility/wall-unification/closure-gap-results.md#r4--periodic-closure-gap-recurrence) | wave-19 | Proved | Every cyclic binary word on a positive-denominator row | Corollary | corollary | `family:canonical-carry-cocycle` | Subtracting the rational fixed-profile recurrence from RE-R1's canonical carry recurrence and scaling by 2^{n-1} gives the periodic affine gap equation; positive D makes its periodic solution unique |
| [CRF-C1](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#c1--exact-low-order-canonical-loss-census) | wave-7 | Certified exhaustive computation | Every gap necklace on all 43 positive-D rows with 2<=n<=12; 608 necklaces | Historical or diagnostic only | historical reference | none | The exact census validates bridge reconstruction, weighted loss, and CRF-R5 and finds only trivial-cycle repetitions; uniform symbolic results now govern each live statement |
| [CRF-C2](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#c2--low-loss-primitive-template-census-through-n18) | wave-7 | Certified exhaustive computation | Every gap necklace on all 99 positive-D rows with 2<=n<=18; 26911 necklaces and the declared AB-strip low-loss records | Historical or diagnostic only | historical reference | none | The finite singleton-minimizer and template frequencies are overtaken for live use by the complete symbolic rank-zero/singleton chain and retain no theorem dependency role |
| [CRF-F1](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-f1--lagarias-rational-cycle-theorem) | wave-8 | Imported proved theorem | Every parity vector with D!=0 | Corollary | corollary | `family:affine-cycle-foundations` | CC-R3 and CC-R4 give the same unique rational-cycle and reduced-denominator statement; odd-step gap roots are a coordinate restriction |
| [CRF-F2](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-f2--integer-cycle-criterion-and-rotation-invariance) | wave-8 | Imported proved result | Every cyclic odd-step gap word with positive D | Corollary | corollary | `family:affine-cycle-foundations` | CC-R5 gives one-root divisibility and parity realization; compressing zero runs yields the displayed odd-step recurrence and root invariance |
| [CRF-F3](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-f3--cyclic-smith-normal-form) | wave-8 | Repository proved theorem | Every sparse cyclic parity matrix | Equivalent realization | absorbed | `IA-R1` | CRF-F3 explicitly imports ML-R4 and ML-R5; IA-R1 contains the same single cyclic obstruction quotient after the transfer-basis identification |
| [CRF-F4](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-f4--canonical-ab-floor-root) | wave-9 | Imported repository result | Every cyclic nonnegative odd-step gap word on a positive-D row | Retained separate | independent IA code required | `family:mechanical-root-bridge-geometry` | The centered-walk maximum gives the mechanical prefix inequality; the minimum-F tie-break among maximum roots defines the canonical loss coordinate without changing arithmetic by CRF-F2 |
| [CRF-F5](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-f5--mechanical-trough-identity) | wave-5 | Imported proved repository result | Lower-mechanical word at its displayed trough root | Corollary | corollary | `family:rank-zero-singleton-exclusion` | AB-R5--AB-R8 identify M_u_z as the mechanical necklace minimum |
| [CRF-F6](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-f6--minimal-cycle-primitive-reduction) | wave-5 | Proved | Every cycle written with least positive period | Corollary | corollary | `family:rank-zero-singleton-exclusion` | Affine branch iteration proves a least-period cycle word is primitive |
| [CRF-F7](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-f7--zero-bridge-cycle-exclusion) | wave-5 | Proved from CRF-F5 CRF-F6 and imported Knight theorem | Zero bridge as a least-period positive integer cycle candidate | Corollary | corollary | `family:rank-zero-singleton-exclusion` | Coprime rows are Knight high-cycle words and noncoprime rows are imprimitive |
| [CRF-F7.1](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-f71--all-row-zero-bridge-cycle-exclusion) | delta-2026-07-24-low-rank | Proved from CRF-F6--CRF-F7 and affine fixed-point reduction | Every row with 1<=u<n and D=2^n-3^u>0, without a least-period hypothesis on the displayed zero word | Corollary | corollary | `family:rank-zero-singleton-exclusion` | The mechanical zero word is the gcd-fold power of its reduced coprime zero word; their affine compositions have the same unique fixed point, and primitivity makes the reduced word the least-period representation excluded by CRF-F7 |
| [CRF-F8](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-f8--explicit-canonical-root-low-entry-and-singleton-suffix) | wave-12 | Proved from CRF and selector foundations | Every sufficiently long positive integer-cycle candidate at the canonical maximum-walk AB-floor root; singleton suffix additionally assumes 0<alpha<1/3 and 3B+C<n | Retained separate | independent IA code required | `family:canonical-root-low-entry` | CRF-R1 and CRF-F5 bound the canonical-root coordinate by m_A; the explicit Rhin estimate forces lift zero through SP-R1 and SP-R5, while SP-R3 pins the long suffix entrance |
| [CRF-R1](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r1--exact-rooted-defect-formula) | wave-9 | Proved | Every CRF-F4 canonically rooted gap word | Corollary | corollary | `IA-R2` | Substituting the bridge prefix defect into the rooted numerator gives the exact weighted value and loss; IA-R2.11 is its level-set coarea expansion |
| [CRF-R10](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r10--scaling-and-band-depth-laws) | wave-9 | Proved from CRF-F5 and CRF-R7 | Every positive-D AB-strip row and every admissible rooted-loss band | Retained separate | independent IA code required | `family:mechanical-root-bridge-geometry` | Mechanical weight summation gives the two-sided m_A scale; combining the exact admissible residue with CRF-R7 gives the support bound at each arithmetic band |
| [CRF-R11](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r11--exact-one-interval-and-two-token-syndromes) | wave-9 | Proved for legal maximum-rooted bridges | Every legal token-rank-one or token-rank-two bridge in the binary-increment AB strip | Retained separate | independent IA code required | `family:mechanical-root-bridge-geometry` | IA-R2.10 classifies legal rises, IA-R2.11 gives interval costs, and CRF-R4 gives the exact modulus-4D and modulus-8D syndromes |
| [CRF-R12](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r12--every-legal-singleton-bridge-is-primitive) | wave-9 | Proved | Every legal singleton bridge on any positive-D AB-strip row | Retained separate | independent IA code required | `family:rank-zero-singleton-exclusion` | The singleton gap defect has one +1 and one -1; it cannot be periodic relative to the repeated mechanical increment word |
| [CRF-R13](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r13--exact-canonical-rerooting-of-singleton-bridges) | wave-9 | Proved | Every legal singleton bridge with d=gcd(u z) | Retained separate | independent IA code required | `family:rank-zero-singleton-exclusion` | Maximum-walk reroots lie in one phase class modulo u/d; monotonic mechanical weights make the final occurrence the unique minimum-F canonical root |
| [CRF-R14](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r14--exact-total-loss-decomposition) | wave-16 | Proved | Every canonical maximum-rooted bridge and its rotation class | Corollary | corollary | `family:root-competition-wall` | Adding and subtracting the canonical rooted numerator splits total loss exactly into nonnegative rooted bridge loss and root-competition loss |
| [CRF-R15](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r15--cycle-facing-total-wall-inequality) | wave-16 | Proved necessary condition, conditional on the imported Barina verification | Every least-period nontrivial positive integer cycle under the imported verified basin | Corollary | corollary | `family:root-competition-wall` | CRF-R14 and rho_min/D>=2^71 immediately give the displayed total-wall upper bound after using M_{u,z}=D m_A |
| [CRF-R16](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r16--universal-first-defect-valuation) | wave-16 | Proved for every nonzero legal maximum-rooted bridge | Every nonzero legal bridge at the canonical maximum root | Retained separate | independent IA code required | `family:first-loss-cylinder` | The first positive bridge phase has unit height and contributes the unique least dyadic exponent in the exact positive loss expansion, fixing v_2(Delta) exactly |
| [CRF-R17](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r17--exact-arithmetic-band-and-first-loss-cylinder-pinning) | wave-16 | Proved from CRF-R4 and CRF-R16 | Every admissible nonzero maximum-rooted bridge with the displayed first phase and e>=1 for the congruence; the p=1 exclusion is in the IA AB strip | Retained separate | independent IA code required | `family:first-loss-cylinder` | Combining the exact admissible loss band with CRF-R16 selects the unique exact-valuation lift for j and pins every integer candidate to the mechanical dyadic prefix cylinder |
| [CRF-R18](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r18--pinned-suffix-prefix-completion-identity) | wave-16 | Proved conditional only on the stated contact-cut and integer-cycle hypotheses | A legal bridge permanently returned to zero at the mechanical kth-one cut and an integer-cycle completion through the common suffix | Retained separate | independent IA code required | `family:contact-cut-completion` | Affine concatenation and the unique suffix-cylinder residue give the exact prefix loss factorization, unique completing numerator, rotated-numerator quotient, and strict completion range |
| [CRF-R19](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r19--contact-cut-first-defect-and-support-reduction) | wave-16 | Proved from CRF-R16 and CRF-R18 | Every nonzero prefix bridge under the CRF-R18 contact-cut hypotheses | Retained separate | independent IA code required | `family:contact-cut-completion` | Odd factorization transfers the universal first-defect valuation to K_B; the localized positive loss expansion yields exact support bounds and the rank-one identity |
| [CRF-R2](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r2--separable-discrete-convexity) | wave-9 | Proved | Formal nonnegative integral defect heights in the CRF-R1 coordinate | Corollary | corollary | `IA-R2` | The second difference and marginal loss follow termwise from the IA-R2/CRF-R1 dyadic weighted formula |
| [CRF-R20](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r20--dual-ternary-cylinder-address-and-backward-block-recurrence) | wave-17 | Proved | Every suffix cut of the mechanical parity word | Retained separate | independent IA code required | `family:dual-rho-cylinder-address` | The suffix parity residue has a least ternary endpoint residue whose unique block quotients satisfy exact backward binary and forward ternary recurrences |
| [CRF-R21](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r21--cap-validity-forces-a-zero-carry-interval) | wave-17 | Proved from CRF-R20 | Every CRF-R20 cut satisfying h_k<2^{B_k} | Corollary | corollary | `family:dual-rho-cylinder-address` | Nonnegative ternary digits at places at least 2^{B_k} must vanish, so cap validity gives the displayed zero-carry interval and constant endpoint |
| [CRF-R22](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r22--dual-singleton-and-exact-cross-radix-pinning) | wave-17 | Proved from CRF-R20–CRF-R21 under the stated modulus-domination hypothesis | Every zero-carry cut interval with 3^L>2^{ell_t} | Retained separate | independent IA code required | `family:dual-rho-cylinder-address` | Composition across the zero-carry interval gives a ternary congruence; the exact suffix-length identity and modulus domination make its binary-range representative unique |
| [CRF-R23](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r23--direct-backward-recurrence-precision-law) | wave-17 | Proved implementation law for the CRF-R20 recurrence; not an impossibility theorem for other representations | Direct modular evaluation of the CRF-R20 backward recurrence through the stated remaining blocks | Negative boundary | independent IA code required | `family:dual-rho-cylinder-address` | Each exact division by three consumes one ternary digit of precision, forcing terminal exponent J+c and exponent u-k for the stated zero-carry test |
| [CRF-R24](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r24--mixed-radix-cylinder-pair-composition) | wave-17 | Proved | Every concatenation W=UV of binary words | Retained separate | independent IA code required | `family:mixed-radix-rho-cylinder-composition` | The unique binary lift a and ternary quotient b compose the least entrance and endpoint residues exactly, giving a two-coordinate cylinder monoid law |
| [CRF-R25](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r25--mixed-radix-no-lift-factorization) | wave-17 | Proved from CRF-R24 | Every CRF-R24 concatenation with b=0 and 3^{u_U}>2^{n_V} | Corollary | corollary | `family:mixed-radix-rho-cylinder-composition` | The zero ternary quotient and strict radix domination force the binary lift a=0 and exact entrance-endpoint matching, after which CRF-R24 factors the cylinder pair |
| [CRF-R26](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r26--cross-determinant-prefix-completion) | wave-17 | Proved from CRF-R18–CRF-R19 and CRF-R25 under the stated contact-factorization hypotheses | Every cap-valid no-lift suffix factorization with a candidate prefix closing cyclically | Retained separate | independent IA code required | `family:mixed-radix-rho-cylinder-composition` | The factored cylinder endpoints force the prefix numerator to the cross determinant Xi(U,V); contact completion then transfers strict range, valuation, support, parity, and prefix-agreement tests to A-Xi |
| [CRF-R28](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r28--ordered-christoffel-cross-determinant-recurrence) | wave-18 | Proved | Every ordered binary-word pair and in particular the neighboring Christoffel trace under the two stated Stern–Brocot moves | Retained separate | independent IA code required | `family:christoffel-rho-cylinder-residual` | Exact numerator concatenation makes the ordered fixed-point cross determinant multiply only by a pure power of two or three, yielding a compact exponent recurrence from neighboring base pairs |
| [CRF-R29](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r29--favorable-node-no-lift-exclusion) | wave-18 | Proved conditional exclusion from CRF-R25 and CRF-R28, with the terminal child discharged by the imported mechanical-cycle exclusions | Every CRF-R25 no-lift contact factorization satisfying the displayed size and ternary-valuation inequalities | Retained separate | independent IA code required | `family:christoffel-rho-cylinder-residual` | The cross equation and favorable valuation force zero terminal residual; the resulting child fixed point is excluded by sign, imported Knight, or least-period primitivity |
| [CRF-R3](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r3--weighted-support-bounds) | wave-9 | Proved | Every nonnegative bridge-height profile with the declared positive phase set | Corollary | corollary | `IA-R2` | IA-R2.11 bounds every height-h phase by its first h coarea layers; the mechanical-weight identity gives the displayed row bounds |
| [CRF-R30](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r30--standard-pair-favorable-node-incompatibility) | wave-18 | Proved from the CRF-R28 ordered grammar | Every node of the ordered standard-pair trace based at parity blocks (1 10) | Negative boundary | independent IA code required | `family:christoffel-rho-cylinder-residual` | The exact determinant exponents equal the opposite word length and one-count minus one, so neither orientation can satisfy both favorable-node inequalities |
| [CRF-R31](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r31--one-ternary-digit-residual-confinement) | wave-18 | Proved from CRF-R25, CRF-R29's cross equation, and CRF-R30 | Every standard left-right orientation satisfying the no-lift and displayed size inequalities | Retained separate | independent IA code required | `family:christoffel-rho-cylinder-residual` | The exact standard-pair determinant leaves terminal mismatch valuation u_U-1; the strict size window confines it to two signed one-digit ternary possibilities fixed by length parity |
| [CRF-R32](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r32--cycle-facing-weighted-support-budget) | wave-18 | Proved from CRF-R3 and CRF-R14–CRF-R15, conditional on the imported Barina verification used by CRF-R15 | Every hypothetical least-period nontrivial positive integer cycle under the imported verified basin | Retained separate | independent IA code required | `family:cycle-facing-support-budget` | The total-wall inequality bounds canonical rooted loss; the positive exact loss weights then give a weighted support budget and strict rank thresholds |
| [CRF-R33](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r33--standard-pair-residual-divisibility) | wave-18 | Proved from CRF-R29–CRF-R31 | Every CRF-R31 standard orientation; the sign collapse additionally assumes D_V<0 | Retained separate | independent IA code required | `family:christoffel-rho-cylinder-residual` | Substitution of the confined residual and exact standard-pair determinant into the cross equation yields a sharp divisibility filter; negative child determinant fixes the residual sign |
| [CRF-R34](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r34--exact-complete-cyclic-response-of-a-legal-singleton) | wave-5 | Proved | Every legal singleton phase on the lower-mechanical trough word | Corollary | corollary | `family:rank-zero-singleton-exclusion` | CRF-R34 gives the complete rotated numerator response and root competition |
| [CRF-R35](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r35--exact-bridge-gauge-and-green-superposition) | pilot | Proved | Every legal canonical bridge | Equivalent realization | absorbed | `IA-R2` | RE-R5 derives the same fixed mechanical Green equation after the weighted gauge |
| [CRF-R36](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r36--green-column-partition-and-singleton-relative-floor-bounds) | wave-7 | Proved from CRF-R35 | Every positive-D AB-strip mechanical row; singleton conclusions require a legal singleton | Retained separate | independent IA code required | `family:green-floor-geometry` | CRF-R35 gives the positive Green inverse; partition of the mechanical forcing yields the probability measure and exact singleton coordinate formulas, while balanced weights give the row-uniform bounds |
| [CRF-R37](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r37--knight-one-defect-reverse-root-residual) | wave-5 | Proved from Knight cancellation and CRF-R34 | Coprime row with 0<z<=u and a legal singleton | Corollary | corollary | `family:rank-zero-singleton-exclusion` | Knight reversal plus CRF-R34 gives the exact three-monomial residual |
| [CRF-R38](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r38--one-variable-knight-polynomial-and-reversal-discrepancy) | wave-5 | Proved from CRF-R37 | Coprime positive-denominator row with 0<z<=u | Corollary | corollary | `family:rank-zero-singleton-exclusion` | The canonical Knight unit converts CRF-R37 to gamma^(delta+1)-gamma+1=0 |
| [CRF-R39](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r39--short-side-knight-polynomial-and-opposite-edge-filter) | wave-5 | Proved from CRF-R38 | Coprime legal singleton with complementary distance m=z-delta | Corollary | corollary | `family:rank-zero-singleton-exclusion` | CRF-R39 gives the complementary polynomial and opposite-edge radical filter |
| [CRF-R4](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r4--exact-rooted-loss-congruence) | wave-9 | Proved from CRF-F2 and CRF-R1 | Every canonically rooted legal gap word | Corollary | corollary | `family:mechanical-root-bridge-geometry` | CC-R5/CRF-F2 gives D\|F at the canonical root and CRF-R1 gives F=M-Delta; oddness yields the exact modulus-2D refinement |
| [CRF-R40](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r40--complete-exclusion-of-the-coprime-delta1-singleton-family) | wave-5 | Proved from CRF-R38 | Coprime positive-denominator legal singleton with delta=1 | Corollary | corollary | `family:rank-zero-singleton-exclusion` | Order-six reduction forces all primes of D to be 7 and parity gives a contradiction |
| [CRF-R41](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r41--exact-fixed-boundary-distance-resultant-divisibility) | wave-5 | Proved from CRF-R38 CRF-R39 | Coprime integer-admissible legal singleton | Corollary | corollary | `family:rank-zero-singleton-exclusion` | Resultant Bezout identities give the two exact divisibilities |
| [CRF-R42](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r42--exact-exclusion-of-every-noncoprime-singleton-row) | wave-4 | Proved | Every legal singleton on a row with gcd(n u)>1 | Corollary | corollary | `IA-R3` | CRF-R46 reduces admissibility to the cofactor gate and the CRF-R42 factorization makes the singleton loss a cofactor unit |
| [CRF-R43](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r43--dual-resultant-divisibility-and-uniform-size-bounds) | wave-5 | Proved for coprime positive-denominator AB rows | Coprime integer-admissible legal singleton with 1<=delta<z<u | Corollary | corollary | `family:rank-zero-singleton-exclusion` | Dual resultants are nonzero and obey explicit Mahler bounds |
| [CRF-R44](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r44--complete-coprime-singleton-exclusion) | wave-5 | Proved conditional on imported Barina 2^71 basin | Coprime legal singleton proposed to encode a nontrivial positive cycle | Corollary | corollary | `family:rank-zero-singleton-exclusion` | CRF-R43 plus CC-R11 excludes n>=3423 and CB-R8 excludes the finite front |
| [CRF-R45](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r45--complete-singleton-bridge-exclusion) | wave-5 | Proved conditional on imported Barina 2^71 basin | Every legal singleton proposed to encode a nontrivial positive cycle | Corollary | corollary | `family:rank-zero-singleton-exclusion` | CRF-R44 handles coprime rows and IA-R3.30 handles noncoprime rows |
| [CRF-R46](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r46--universal-noncoprime-geometric-cofactor-gate) | wave-4 | Proved for every legal canonical bridge | Every legal canonical bridge on a row with gcd(n u)>1 | Corollary | corollary | `IA-R3` | The mechanical numerator factorization gives D\|F(L) only if S_d\|Delta(L) |
| [CRF-R47](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r47--universal-coprime-bridge-laurent-polynomial) | pilot | Proved | Every legal canonical bridge in a coprime row | Equivalent realization | absorbed | `IA-R2` | RE-R3 proves the lifted-height identity and modular character formula |
| [CRF-R48](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r48--noncoprime-block-loss-and-fourier-decomposition) | pilot | Proved | Concatenated endpoint-zero legal reduced bridges on a noncoprime row | Retained separate | independent IA code required | `IA-R3` | RT-R8 identifies the cyclic derivative but not the complete legal concatenation and cofactor theorem |
| [CRF-R49](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r49--identical-unit-cell-defects-over-arbitrary-repeated-backgrounds) | pilot | Proved | Legal repeated backgrounds with one identical legal unit-cell defect on a nonempty proper block subset | Corollary | corollary | `IA-R3` | IA-R3.31 combines CRF-R48 loss decomposition with the Wave 4 CRF-R46 cofactor gate |
| [CRF-R5](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r5--injectivity-of-canonical-rooted-ab-loss) | wave-9 | Proved from the Lagarias rational-cycle framework | Canonically rooted gap words at fixed (n u) | Retained separate | independent IA code required | `family:mechanical-root-bridge-geometry` | The loss recovers F and the rational start F/D; deterministic parity iteration recovers the rooted word and canonical necklace |
| [CRF-R50](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r50--coprime-knight-order-endpoint-derivative) | pilot | Proved | Every coprime row | Corollary | corollary | `IA-R2` | T9 derives the complete endpoint formula and lossless criterion from the lifted-height character |
| [CRF-R51](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r51--legal-low-rank-caps-and-signed-endpoint-polynomials) | wave-6 | Proved | Coprime positive-D rows and nonempty J subset of {1,...,z-1} | Corollary | corollary | `family:sparse-cap-complexity-exclusion` | CRF-R47 and CRF-R50 prove legality, endpoint compression, and the exact Q_J(gamma) criterion |
| [CRF-R52](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r52--complete-coprime-exclusion-of-one-low-rank-knight-interval) | wave-6 | Proved conditional on the imported Barina 2^71 basin | Coprime CRF-R51 cap with one interval J=[a,b] inside {1,...,z-1} | Corollary | corollary | `family:sparse-cap-complexity-exclusion` | CRF-R51 supplies the trinomial and resultant divisibility; CRF-R44 plus CB-R8 give the asymptotic and finite-front discharge |
| [CRF-R53](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r53--cyclotomic-component-gates-for-noncoprime-multi-defects) | wave-4 | Proved | CRF-R48 integral defect polynomial on a noncoprime concatenated reduced-block tuple | Corollary | corollary | `IA-R3` | CRF-R48 gives a common modular root with every homogeneous cyclotomic factor; resultant Bezout identities and the two-defect order calculation give the stated gates |
| [CRF-R54](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r54--low-rank-cap-resultant-and-mahler-gates) | wave-6 | Proved | Every coprime CRF-R51 cap for nonempty J subset of {1,...,z-1} | Corollary | corollary | `family:sparse-cap-complexity-exclusion` | CRF-R51 gives the modular common root; the algebraic-unit argument and Euclidean/Mahler bounds give nonzero resultant divisibility and size gates |
| [CRF-R6](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r6--exact-legal-maximum-rooted-bridge-language) | wave-1 | Proved | Every legal maximum-walk rooted gap word and conversely every displayed nonnegative bridge array | Corollary | corollary | `IA-R2` | IA-R2.10 restates the exact bridge-language equivalence with the same endpoint and step constraints |
| [CRF-R6a](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r6a--unique-coprime-maximum-root) | delta-2026-07-24 | Proved from CRF-R6 and the coprime cycle lemma | Every cyclic nonnegative gap word of weight z with gcd(u,z)=1 | Retained separate | independent IA code required | `family:mechanical-root-bridge-geometry` | The coprime centered prefix values C_t=uP(t)-tz are pairwise distinct, so their unique maximum gives the unique rotation satisfying the legal floor inequalities; CRF-R6 supplies the inverse bridge map |
| [CRF-R7](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r7--universal-isolation-and-support-walls) | wave-9 | Proved from CRF-R1 and CRF-R3 | Every nonzero legal bridge in the positive-D AB strip | Corollary | corollary | `family:mechanical-root-bridge-geometry` | CRF-R3's phase cost and the mechanical weight lower bound give the absolute and support walls; CRF-F5 transfers the rooted wall to cyclic floor loss |
| [CRF-R8](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r8--exact-laminar-interval-token-decomposition) | wave-1 | Proved | Every legal bridge in the CRF maximum-rooted language | Corollary | corollary | `IA-R2` | IA-R2.11 applies scalar coarea to the CRF loss and retains the interval-token boundary interpretation |
| [CRF-R9](../../../../docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md#crf-r9--unrestricted-rooted-rank-one-minimum) | wave-9 | Proved | Every nonzero legal maximum-rooted bridge in the AB strip | Corollary | corollary | `family:rank-zero-singleton-exclusion` | IA-R2.10 forces the first positive height to be a legal unit rise and IA-R2.11 gives its cost; legal singleton bridges attain every candidate minimum |
| [L0.1](../../../../docs/research/integer-admissibility/abc/layer0/abc-layer0-results.md#l01--direct-ab-envelope-input) | wave-23 | Proved | Every positive-denominator AB row in the Layer 0 notation | Corollary | corollary | `family:row-arithmetic-finite-bounds` | CB-R3 is the governing stronger Direct AB Envelope; its exact exponential denominator bound and the AB-strip relation imply the displayed z/epsilon estimate after the standard exponential lower bound |
| [L0.2](../../../../docs/research/integer-admissibility/abc/layer0/abc-layer0-results.md#l02--barina-basin-closure) | wave-23 | Certified, using the canonical proof plus external verification | Every positive integer cycle row whose AB minimum is below 2^71 under the imported Barina verification | Corollary | corollary | `family:verified-basin-cycle-exclusion` | This is the local ABC restatement of the same imported Barina basin implication already used and scoped in CB-R8 and CB-R11 |
| [L0.3](../../../../docs/research/integer-admissibility/abc/layer0/abc-layer0-results.md#l03--layer-0-exclusion-criterion) | wave-23 | Proved/certified as an imported Layer 0 result | Every positive-denominator AB row satisfying epsilon>z/2^71 under the imported Barina verification | Corollary | corollary | `family:verified-basin-cycle-exclusion` | Substitution of the displayed epsilon inequality into L0.1 puts the AB minimum below 2^71, after which L0.2 gives the exclusion; both governing inputs are already canonical |
| [L0.4](../../../../docs/research/integer-admissibility/abc/layer0/abc-layer0-results.md#l04--program-interpretation) | wave-23 | Established program handoff | The ABC workflow after applying L0.1–L0.3 | Historical or diagnostic only | historical reference | `historical:L0.4` | This heading restates the survivor strip as program routing and contains no additional verified mathematical claim beyond L0.1–L0.3 |
| [L1-R0](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r0--layer-0-survivor-window-entry) | wave-24 | Proved in IAP-L1-FP, L1.14. This is the discharged I01.a window-entry obligation | Every Layer 0 survivor row | Corollary | corollary | `family:verified-basin-cycle-exclusion` | Dividing the L0.3 survivor inequality by u and applying the displayed exact rational bounds places every survivor slope strictly between 3/2 and 8/5 |
| [L1-R1](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r1--gap-word-rotation-coding) | wave-24 | Proved (standard Sturmian / rotation coding) | Every AB mechanical support-gap word with 1<n/u<2 and every finite centered local factor | Retained separate | independent IA code required | `family:sturmian-wall-geometry` | Mechanical floor differences give the exact rotation coding, and every finite local factor is represented by a connected phase-cylinder interval with an integral residue coordinate |
| [L1-R10](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r10--cf-small-bounded-defect-classification) | wave-25 | Proved | Every main-cylinder occurrence satisfying delta J<u; survivor inheritance additionally assumes the Layer 0 survivor band | Retained separate | independent IA code required | `family:cf-small-determinant-classification` | The CF-small inequality bounds the determinant defect, places P/J at convergent or intermediate-convergent quality, and identifies every fixed coprime pair and defect with an affine Diophantine ray |
| [L1-R11](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r11--dominant-endpoint-slack) | wave-25 | Proved as an algebraic reduction | Every displayed entrance, active phase, and comparison phase with positive A_{p,t} when the center lower endpoint and cap upper endpoint dominate | Retained separate | independent IA code required | `family:parent-anchor-endpoint-interface` | Clearing denominators turns active emission into one exact integer slack and an equivalent real endpoint comparison |
| [L1-R12](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r12--parent-anchor-factorization) | wave-25 | Proved | Every determinant-one parent row with active phase U_par+2 comparison phase 2 and displayed entrance offset | Retained separate | independent IA code required | `family:parent-anchor-endpoint-interface` | Exact affine transport through the fixed parent-anchor segment factors the comparison endpoint and its coefficient, making the endpoint sign depend on the parent data rather than the entrance offset |
| [L1-R2](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r2--general-wall-depth-lemma) | wave-24 | Proved | Every connected local-word cylinder supplied by L1-R1 | Corollary | corollary | `family:sturmian-wall-geometry` | Substituting the integral phase residue into the cylinder inequalities translates occurrence exactly to integer depth between zero and the scaled width; adjacent boundaries are the two equality walls |
| [L1-R3](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r3--main-cylinder-determinant-theorem) | wave-24 | Proved | Every AB mechanical row with 1/2<s<3/5 and every support index j | Retained separate | independent IA code required | `family:sturmian-wall-geometry` | The exact radius-three cylinder for 2212121 becomes the intrinsic determinant interval 0<=Jn-Pu<8u-5n, attaching a canonical defect pair to every occurrence |
| [L1-R4](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r4--radius-3-wall-neighborhood-theorem) | wave-24 | Proved | Every AB mechanical row with 1/2<s<3/5 in the displayed three adjacent radius-three cylinders | Retained separate | independent IA code required | `family:sturmian-wall-geometry` | Exact rotation-cylinder endpoints partition the complete wall neighborhood into three named words and two determinant-depth walls |
| [L1-R5](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r5--determinant-one-cylinder-forcing) | wave-24 | Proved | Every determinant-one parent row with M=8u-5n>1 at support index V_par+1 | Corollary | corollary | `family:determinant-ray-geometry` | The determinant-one identity sets L1-R3 depth to one inside the main cylinder and directly gives the active support adjacency and phase formula |
| [L1-R6](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r6--semiconvergent-chain-determinant-invariance) | wave-24 | Proved | Every displayed semiconvergent affine chain based on a determinant-one parent and seed | Corollary | corollary | `family:determinant-ray-geometry` | Bilinearity preserves determinant one under translation by the parent vector, while substitution into 8u-5n gives the exact linearly growing margin |
| [L1-R7](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r7--positive-delta-determinant-perturbation) | wave-24 | Proved | Every displayed positive one-count deficit from a determinant-one boundary row and its semiconvergent chain | Retained separate | independent IA code required | `family:determinant-ray-geometry` | The one-count perturbation changes determinant and cylinder margin by exact affine amounts, yielding the precise no-wrap same-cylinder survival threshold along the ray |
| [L1-R8](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r8--epsilon-boundary-sign-identity) | wave-25 | Proved | Every top positive-D row and one-count deficit Delta in the displayed Layer 0 slack coordinates | Corollary | corollary | `family:determinant-ray-arrival` | Substitution of u=u_max-Delta into epsilon and z gives the exact affine slack identity; the Layer 0 gate then yields the displayed necessary scale for positive-defect survivor rows |
| [L1-R9](../../../../docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md#r9--arrival-region-theorem-for-determinant-rays) | wave-25 | Proved | Every displayed determinant-one parent ray with fixed boundary offset Delta | Retained separate | independent IA code required | `family:determinant-ray-arrival` | The exact same-cylinder and CF-small inequalities give two explicit arrival indices, partitioning the selected ray into a long wide-window handoff and a later bounded-defect branch |
| [L2-R1](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r1--gate-gap-and-integer-slack-equivalence) | wave-26 | Proved (algebraic identity from the endpoint definitions) | Every center-to-cap endpoint comparison with positive cleared coefficient A_{p,t} | Corollary | corollary | `family:parent-anchor-endpoint-interface` | Moving the integral cap endpoint inside the ceiling converts L1-R11's integer slack exactly into the gate gap and makes their signs equivalent |
| [L2-R10](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r10--repointing-identity) | wave-26 | Proved algebraically for any chosen positive-defect minimizer | Every L2-R6 comparison with any selected positive-defect minimizer | Corollary | corollary | `family:profile-clearance-obstruction` | Evaluating L2-R7 at a true new minimizer and substituting into L2-R6 cancels the old-witness response and yields the exact repointed closure inequality |
| [L2-R11](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r11--witness-version-of-the-repointed-inequality) | wave-26 | Proved | Every L2-R6 comparison and any fixed witness phase | Corollary | corollary | `family:profile-clearance-obstruction` | The tropical maximum in L2-R7 dominates every fixed switch margin, so the same cancellation gives a sufficient witness inequality without identifying the true minimizer |
| [L2-R12](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r12--moving-two-arc-kernel) | wave-27 | Proved (algebraic factorization of the cyclic Green kernel) | Every L2-R4 positive-defect response and any target phase s_h | Retained separate | independent IA code required | `family:two-arc-green-factorization` | Cutting cyclic Green transport at phases 2 and s_h factors the repointed kernel into two arcs with one constant sign scalar on each arc |
| [L2-R13](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r13--two-arc-factorization-and-good-sign-regime) | wave-27 | Proved (conditional algebra) | Every L2-R12 cut in the exact good-sign range A_Delta<B_h<1; the positive decomposition additionally assumes the displayed transported source-mass signs | Retained separate | independent IA code required | `family:two-arc-green-factorization` | The two scalar arc factors have opposite signs exactly in the declared range, yielding an exact positive two-mass closure inequality when the source masses have the stated signs |
| [L2-R14](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r14--reflected-interval-product-formula-for-b_h) | wave-27 | Proved (algebraic identity from transport product factorization) | Every L2-R13 parent-anchor cut with the displayed centered-gate correction | Corollary | corollary | `family:two-arc-green-factorization` | Factoring transport through the parent anchor expresses B_h as the reflected interval product plus the exact centered-gate correction and translates the good-sign bounds to two arc contractions |
| [L2-R15](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r15--exponential-discrepancy-dictionary) | wave-27 | Proved for the discrepancy dictionary and leading-order arc-contraction equivalences | Every cyclic interval of a positive-defect mechanical profile; exact good-sign still uses the L2-R14 correction | Corollary | corollary | `family:two-arc-green-factorization` | Writing powers of two as powers of three converts every transport product to exponential interval discrepancy and rewrites the two leading-order contractions as an exact count window |
| [L2-R16](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r16--reflected-minimizer-law--theorem-target) | wave-27 | Superseded (as stated) by L2-R21 | The tested positive-defect parent-anchor panels and the operational minimizer-defined offset | Historical or diagnostic only | historical reference | `historical:L2-R16` | The displayed law is circular because its offset was defined from the observed minimizer; L2-R21 supplies the noncircular open target and L2-R10 retains the proved minimizer algebra |
| [L2-R17](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r17--switch-to-profile-collapse) | wave-28 | Proved (two-line algebraic identity) | Every L2-R7 switch functional and every pair of cyclic phases | Corollary | corollary | `family:run-skeleton-minimum` | Baseline terms cancel in pairwise switch differences, making switch maximization exactly equivalent to minimizing the positive-defect profile |
| [L2-R18](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r18--pairwise-interval-cocycle-comparison) | wave-28 | Superseded (underlying identity and equivalence proved) | Every pair of phases in the positive-defect cyclic profile | Historical or diagnostic only | historical reference | `historical:L2-R18` | The valid all-phase cocycle comparison route is superseded by the valley and run-skeleton compression L2-R19--L2-R24; its identity remains only a cross-check |
| [L2-R19](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r19--valley-band-lemma) | wave-28 | Proved | Every near-critical AB mechanical block skeleton containing at least one B block | Retained separate | independent IA code required | `family:run-skeleton-minimum` | Exact A and B valley maps shifted by the A fixed point have nonnegative transport and strictly positive B source, so every cyclic valley lies strictly above one |
| [L2-R2](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r2--parent-anchor-clearance-formula-and-obstruction-ladder) | wave-26 | Proved (algebraic derivation from R12 of Layer 1 and L2-R1) | Every canonical determinant-one parent-anchor candidate under the displayed center-to-cap endpoint setup | Corollary | corollary | `family:parent-anchor-endpoint-interface` | L1-R12 evaluates the real parent-anchor cap clearance; flooring subtracts a nonnegative fractional term, and L2-R1 converts negative real clearance through integer slack to an empty active interval |
| [L2-R20](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r20--ab-transition-corollary-and-local-cylinder) | wave-28 | Proved (consequence of L2-R19 and the exact block maps) | Every L2-R19 AB block skeleton | Corollary | corollary | `family:run-skeleton-minimum` | Above the valley band A blocks strictly decrease and B blocks strictly increase, so every global valley minimum lies at an A-to-B transition characterized by the exact 10110 window |
| [L2-R21](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r21--reflected-ab-boundary-offset-non-circular-reformulation) | wave-28 | Open (definition/proof target) | The reflected parent-anchor AB-boundary construction; RAB-1 is proved but RAB-3 and RAB-5 remain open | Conjectural only | conjecture registry | `conjecture:IA-CJ2` | The proved local transition cylinder is already L2-R20; the surviving noncircular claim is that parent-anchor reflection selects an eligible boundary q_h and that q_h is the profile minimizer |
| [L2-R22](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r22--run-level-recurrence-on-the-a---b-skeleton) | wave-28 | Proved (recurrence coordinate change cyclic potential form) | Every cyclic AB run skeleton indexed at its A-to-B transition valleys | Retained separate | independent IA code required | `family:run-skeleton-minimum` | Exact B-run and A-run maps become a positive affine recurrence whose source depends only on the A-run and whose cyclic potential has full-cycle multiplier 3^u/2^n |
| [L2-R23](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r23--forward-interval-comparison-and-automatic-expansion) | wave-28 | Proved (identities and case split) | Every forward interval of an L2-R22 run skeleton rooted at a proposed reflected cut | Corollary | corollary | `family:run-skeleton-minimum` | Subtracting the cut value from the affine interval transport makes every noncontracting interval automatically safe and converts each contracting interval to an exact source-dominance inequality |
| [L2-R24](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r24--contraction-gap-algebra-cg-stack) | wave-28 | Indexed theorem status; exact scope requires disposition audit | Every L2-R22 run skeleton rooted at the reflected cut under the formal Layer 2 sequence hypotheses | Retained separate | independent IA code required | `family:run-skeleton-minimum` | CG-1--CG-3 and full-cycle closure give the exact pinned gap recurrence and complement duality; CG-4 is a proved necessity and formal L2-F24 proves CG-5 source dominance under its stated reflected-cut hypotheses |
| [L2-R25](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r25--multiplier-walk-critical-slope-and-centered-walk-dictionary) | wave-28 | Proved (dictionary and equivalences) | Every L2-R24 run skeleton rooted at a proposed reflected cut | Corollary | corollary | `family:run-skeleton-minimum` | Taking logarithms converts run multipliers to a weighted discrepancy walk and translates multiplier extremality to an endpoint-record condition and the gap theorem to a normalized-tail maximum principle |
| [L2-R26](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r26--ab-christoffel-lemma-from-layer-1-support-gaps) | wave-29 | Mixed: block counts proved; balance and rooted coding open | Every near-critical Layer 1 support-gap word satisfying the isolated-gap AB grouping | Retained separate | independent IA code required | `family:ab-run-skeleton-bridge` | Counting 1- and 2-gaps and grouping 2 as A and 1,2 as B gives the displayed exact A/B block counts and density |
| [L2-R27](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r27--binary-run-skeleton-reduction) | wave-29 | Open as a formal lemma | The theorem slope window conditional on the unproved AB balance bridge L2-R26 | Conjectural only | conjecture registry | `conjecture:IA-CJ3` | The arithmetic window and count manipulations are recorded in L2-R26--L2-R27, but the source retains formal-lemma status because the balanced rooted AB coding has not been proved |
| [L2-R28](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r28--endpoint-root-set-and-centered-walk-characterization) | wave-29 | Open; existence later proved by L2-R29 and reflected membership remains open | Every primitive AB Christoffel run skeleton in the declared critical regime | Conjectural only | conjecture registry | `conjecture:IA-CJ2` | L2-R29 supersedes the existence target for all negative-drift binary skeletons; the surviving new positive claim is reflected-cut membership in the endpoint-root set |
| [L2-R29](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r29--endpoint-root-existence-and-suffix-clearance-dictionary) | wave-29 | Proved | Every cyclic binary skeleton of irrational centered slope and negative full drift | Retained separate | independent IA code required | `family:endpoint-root-clearance` | The unique minimum finite-prefix cut is a strict endpoint root, and reversing a proper prefix gives the exact equivalence between endpoint roots and positive cyclic suffix clearance |
| [L2-R3](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r3--profile-cyclic-affine-recurrence) | wave-26 | Proved (standard cyclic affine recurrence; Green form is a direct consequence) | Every rooted AB mechanical word on a positive-denominator row | Corollary | corollary | `family:affine-cycle-foundations` | The branch recurrence, cyclic fixed solution, and pairwise Green form are direct scalar specializations of the already audited affine-cycle and Green foundations |
| [L2-R30](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r30--finite-critical-window-maximin-criterion) | wave-29 | Proved as a conditional maximin criterion | Every cyclic binary skeleton and proposed reflected cut satisfying the three displayed active-pair count hypotheses | Retained separate | independent IA code required | `family:endpoint-root-clearance` | The universal active-length lower count bounds every cut's clearance above, while the reflected affine barrier supplies the matching lower bound and equality |
| [L2-R31](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r31--active-lower-approximant-pair) | wave-29 | Proved as finite-range arithmetic; row-reported identification data-supported | Every rational slope alpha below lambda_* and finite range 1<=L<m; interval-count consequence assumes balance | Retained separate | independent IA code required | `family:endpoint-root-clearance` | Finite minimization gives positive clearance and the last-admissible lower-record rule; balanced interval counts give the universal lower-count hypothesis of L2-R30 |
| [L2-R32](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r32--dangerous-set-saturation-from-the-modular-farey-neighbor) | wave-29 | Proved as conditional Lemma N | Every coprime rational slope below lambda_* satisfying the displayed modular upper-neighbor bound | Retained separate | independent IA code required | `family:endpoint-root-clearance` | Farey denominator exclusion makes K maximize the finite discrepancy; the width bound then gives the exact floor identity and saturation of all proper suffix lengths |
| [L2-R33](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r33--singleton-barrier-orbit-and-parent-anchor-top-cut-reduction) | wave-29 | Proved as conditional Lemma P | Every coprime lower-mechanical skeleton satisfying L2-R32 and the displayed parent-anchor top-cut congruence | Retained separate | independent IA code required | `family:endpoint-root-clearance` | Dangerous-set saturation leaves the unique top mechanical orbit point; the parent-anchor congruence identifies the reflected cut with it and L2-R30 gives endpoint-root membership |
| [L2-R4](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r4--positive-defect-response-equation) | wave-26 | Proved (algebraic derivation from the recurrence and standard cyclic inversion) | Every aligned baseline and positive-one-count-defect AB mechanical profile pair in the declared row convention | Retained separate | independent IA code required | `family:profile-green-response` | Subtracting the two row profiles localizes forcing exactly to AB word flips and cyclic inversion gives the full response and every pairwise Green contrast |
| [L2-R4A](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r4a--arbitrary-same-row-green-response) | wave-26 | Proved | Every aligned pair of rooted binary words in the same positive-denominator row | Retained separate | independent IA code required | `family:profile-green-response` | The candidate word supplies the homogeneous cyclic transport while mismatch forcing is expressed entirely in the reference profile, giving an exact all-word same-row response beyond the legal-bridge Green theorem |
| [L2-R5](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r5--old-minimizer-witness-bound) | wave-26 | Superseded (underlying bound proved) | Every baseline and positive-defect profile pair with a selected old minimizer | Historical or diagnostic only | historical reference | `historical:L2-R5` | The proved witness inequality is exactly the special case of L2-R6 obtained by dropping its nonnegative minimum-switch term and of L2-R11 with witness s_*=r_0 |
| [L2-R6](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r6--exact-three-term-clearance-decomposition) | wave-26 | Proved (algebraic identity) | Every declared baseline and positive-defect parent-anchor profile pair with old witness and exact new minimum | Retained separate | independent IA code required | `family:profile-clearance-obstruction` | Exact substitution separates clearance change into the linear profile response, nonnegative tropical minimum switch, local transport drift, and baseline coefficient drift, with closure equivalent to exceeding the baseline clearance |
| [L2-R7](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r7--tropical-minimum-form-of-sigma_delta) | wave-26 | Proved (algebraic identity from the minimum definition) | Every L2-R6 baseline and positive-defect profile pair | Corollary | corollary | `family:profile-clearance-obstruction` | Writing the new minimum as a minimum over phases turns its drop below the old witness into the exact maximum of Green contrasts minus baseline heights |
| [L2-R8](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r8--unified-word-perturbation-obstruction-functional) | wave-26 | Proved as an algebraic identity (L2-R6) | Every L2-R6 word perturbation and parent-anchor comparison | Corollary | corollary | `family:profile-clearance-obstruction` | This is L2-R6 regrouped using L2-R7 and the transport drift notation; only the exact functional and closure equivalence are retained |
| [L2-R9](../../../../docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md#l2-r9--transport-cocycle-formula) | wave-26 | Proved (algebraic consequence of transport composition) | Every finite binary segment and the displayed parent-anchor drift specialization | Corollary | corollary | `family:parent-anchor-endpoint-interface` | Ordinary affine composition gives the finite transport numerator cocycle; substitution into the definitions of mu and chi gives the drift formula |
| [ML-R1](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#ml-r1--cyclic-determinant) | wave-8 | Proved | Every nonempty binary parity word | Corollary | corollary | `family:affine-cycle-foundations` | The determinant expansion of CC-R8's cyclic system gives \|D\|; it is the matrix form of the affine fixed-point denominator |
| [ML-R2](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#ml-r2--forced-chain-cofactor-form) | wave-8 | Proved | Every nonzero penultimate minor of the cyclic parity matrix | Corollary | corollary | `family:affine-cycle-foundations` | Deleting one row and column breaks the support cycle and forces a 2^a3^b matching; this is the first SNF proof lemma |
| [ML-R3](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#ml-r3--unit-penultimate-determinant-divisor) | wave-8 | Proved | Cyclic parity matrices with n>=2 | Corollary | corollary | `family:affine-cycle-foundations` | ML-R2 restricts cofactor primes and explicit odd and power-of-two cofactors force their gcd to one |
| [ML-R4](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#ml-r4--cyclic-smith-normal-form) | wave-8 | Proved | Every nonempty binary parity word | Equivalent realization | absorbed | `IA-R1` | ML-R1 and ML-R3 give SNF diag(1,...,1,\|D\|); IA-R1.5 is the same cyclic obstruction quotient in the canonical transfer basis |
| [ML-R5](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#ml-r5--complete-lattice-membership-obstruction) | wave-8 | Proved | Every cyclic parity system A_w x=w | Corollary | corollary | `family:affine-cycle-foundations` | Solving once around gives D x_0=rho(w), exactly CC-R5; ML-R4 explains why the lattice obstruction is scalar |
| [ML-R6](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#ml-r6--adjugate-cokernel-character) | wave-8 | Proved | Every nonsingular cyclic parity matrix and every primitive adjugate row | Equivalent realization | absorbed | `IA-R1` | The adjugate character identifies the cyclic cokernel with Z/\|D\|Z; it is the physical-basis realization of IA-R1's scalar obstruction character |
| [ML-R7](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#ml-r7--generalized-affine-divisor-criterion) | wave-8 | Proved | Accelerated mx+d maps with odd m and d and D_m !=0 | Historical or diagnostic only | historical reference | none | The exact generalized divisor criterion is mathematically valid but lies outside the active Collatz m=3 d=1 IA dependency graph |
| [ML-R8](../../../../docs/research/cycle-bounds/cycle-bounds-results.md#ml-r8--generalized-primitive-cycle-classification) | wave-8 | Proved as an exact criterion | Accelerated mx+d maps under ML-R7 with explicit parity and sign checks | Historical or diagnostic only | historical reference | none | The generalized primitive-cycle classification is outside the active Collatz IA theorem spine and supplies no current dependency |
| [RBN-R1](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#2-rbn-r1--all-root-reciprocal-cut-band) | wave-11 | Proved for hypothetical positive integer cycles in positive-D rows | Every phase of a hypothetical positive integer cycle; reciprocal cuts satisfying both displayed orbit-height bounds | Retained separate | independent IA code required | `family:reciprocal-cut-closure-geometry` | The AB minimum bound propagates through at most u one-steps to bound every phase; two-sided cut lengths then identify both least cylinder representatives with the actual phase coordinates |
| [RBN-R10](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#11-rbn-r10--uniform-two-knight-cap-exclusion) | wave-6 | Proved row threshold; hypothetical-cycle specialization conditional on Hercher and imported verified basin | Coprime legal two-Knight-interval CRF-R51 caps; u>=15430 unconditionally for positive-D rows; cycle-domain conclusions use the declared imports | Corollary | corollary | `family:sparse-cap-complexity-exclusion` | CRF-R51 gives the five-term polynomial and RBN-R9 excludes it above the exact threshold; Hercher--Barina places hypothetical cycles beyond that threshold and gives the interval-count floor |
| [RBN-R11](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#12-rbn-r11--plateau-endpoint-compression-and-cost-alternative) | wave-11 | Exact compression proved with conditional cost conclusion | Nonnegative Knight height profiles with K maximal constant-height intervals; the cost bound additionally requires every nonzero endpoint coefficient to be a 3-adic unit | Retained separate | independent IA code required | `family:sparse-cap-complexity-exclusion` | The endpoint relation compresses to at most K coefficients of height at most 2^(M+1); exact 3-adic valuations identify the unit case and RBN-R9 then forces the displayed height-or-complexity cost |
| [RBN-R12a](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#rbn-r12a-folded-two-wall-quotient) | wave-11 | Proved under the displayed row and cap hypotheses | Coprime positive-D rows with z<u; sign restrictions additionally use cap positivity on the positive real axis | Retained separate | independent IA code required | `family:integral-repayment` | Splitting the unique RBN-R7 quotient at u-z gives the exact two-wall identity, resultant and Smith form; evaluation at the two positive wall roots gives representative-level sign restrictions |
| [RBN-R12b](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#rbn-r12b-reciprocal-positive-representatives) | wave-11 | Proved under the displayed row and cap hypotheses | Every admissible cap J on a coprime positive-D row | Retained separate | independent IA code required | `family:reciprocal-repayment-representatives` | Reciprocal reversal converts cap admissibility into exact finite geometric identities and positive-coefficient representatives, with exact transformations of both resultant norms |
| [RBN-R12c](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#rbn-r12c-the-j13-two-cap) | wave-11 | Proved under the displayed legal cap hypotheses | Every row on which the cap J={1,3} is legal | Retained separate | independent IA code required | `family:reciprocal-repayment-representatives` | The cap polynomial is Phi_10; exact cyclotomic resultant evaluation by gcd(u,10), followed by the forced row congruences, proves D does not divide R_2 uniformly on the legal domain |
| [RBN-R12d](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#rbn-r12d-noncoprime-operator-blocks) | pilot | Proved | Every noncoprime positive-D row | Negative boundary | independent IA code required | `IA-R3` | T10 proves by determinant and cokernel comparison that reduced D_0 blocks omit the RT sheet cofactor |
| [RBN-R2](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#3-rbn-r2--sliding-positive-closure-measure) | wave-11 | Proved for hypothetical positive integer cycles | Every cyclic window of every hypothetical positive integer cycle; the numerator formula additionally assumes the RBN-R1 cut bound | Retained separate | independent IA code required | `family:reciprocal-cut-closure-geometry` | Multiplying the exact one-step ratios gives the positive window mass; cyclic counting gives complement, total-mass, and sliding-difference identities, while RBN-R1 supplies the numerator realization |
| [RBN-R3](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#4-rbn-r3--tame-distinguished-root-norm-decomposition) | wave-11 | Proved for coprime rows at tame modulus prime powers | Coprime rows and p^e exactly dividing D with p not dividing un; monic integral Q for the capped resultant-depth formulas | Retained separate | independent IA code required | `family:prime-local-norm-arithmetic` | The exact resultant Res(X^u-2,2X^z-3)=+-D concentrates all tame intersection valuation on the distinguished Hensel branch and decomposes both capped resultant depths into distinguished and off-diagonal terms |
| [RBN-R4](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#5-rbn-r4--clean-killer-and-factor-degree-criteria) | wave-11 | Proved for monic integral cap polynomials | Every prime p and monic integral cap polynomial Q | Corollary | corollary | `family:prime-local-norm-arithmetic` | RBN-R5.4 is the exact all-prime common-factor criterion for each resultant; if the least factor degree of X^u-2 exceeds deg Q then the required common factor cannot exist |
| [RBN-R5](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#6-rbn-r5--all-prime-diagonaloff-diagonal-decomposition-and-degree-budget) | wave-11 | Proved all-prime common-factor decomposition with tame degree and valuation consequences | Every coprime row and p dividing D for common-factor statements; p not dividing un for degree-budget and capped-depth consequences | Retained separate | independent IA code required | `family:prime-local-norm-arithmetic` | Scaling by the Knight root reduces the binomials to Y^u-1 and Y^n-1, whose gcd is Y-1; removing the distinguished factor makes the two off-diagonal gcds coprime and yields the tame degree budgets |
| [RBN-R6](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#7-rbn-r6--modulus-prime-linear-factor-and-row-gate-vacuity) | wave-11 | Proved for every coprime row and every modulus prime | Every coprime row and every prime p dividing D | Negative boundary | independent IA code required | `family:prime-local-norm-arithmetic` | The Knight unit supplies a distinguished linear factor of both binomials modulo every p dividing D, so the unmodified least factor degree is always one and cannot give a row-wide modulus-prime gate |
| [RBN-R7](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#8-rbn-r7--exact-integral-repayment-quotient-and-content-test) | pilot | Proved | Every coprime positive-D row | Imported unchanged | imported dependency | `IA-R3` | The source is the candidate coprime repayment foundation |
| [RBN-R8](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#9-rbn-r8--sparse-repayment-span-obstruction) | wave-6 | Proved with coefficient-unit hypotheses | Coprime positive-D rows; primal statement requires every nonzero coefficient of Q to be a 3-adic unit and dual statement requires every nonzero coefficient odd | Retained separate | independent IA code required | `family:sparse-cap-complexity-exclusion` | RBN-R7 supplies the integral repayment quotient and distinguished recurrences; zero-run divisibility plus repayment mass yields the exact sparse-span inequalities |
| [RBN-R8.6](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#rbn-r86--singleton-sparse-repayment-specialization) | delta-2026-07-24-low-rank | Proved for every admissible legal singleton on a coprime positive-D row in the strip 0<z<u | Coprime positive-D rows in the IA strip; admissible legal singleton bridges | Corollary | corollary | `family:sparse-cap-complexity-exclusion` | The three-term singleton boundary has three mechanically ordered zero gaps; cyclic pigeonhole and RBN-R8.2--RBN-R8.3 give the exact repayment norm and denominator bounds |
| [RBN-R9](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#10-rbn-r9--row-uniform-sparse-circuit-inequality) | wave-6 | Proved using imported Laurent and Gouillon bounds | Coprime IA strip z<=u; admissible circuits with every nonzero coefficient a 3-adic unit | Retained separate | independent IA code required | `family:sparse-cap-complexity-exclusion` | RBN-R8 combines with Laurent's explicit two-logarithm theorem; Gouillon gives the displayed row-uniform specialization and CRF-R51 gives the height-one asymptotic corollary |
| [RBN-R9.5](../../../../docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md#rbn-r95--coprime-singleton-large-row-exclusion) | delta-2026-07-24-low-rank | Proved using Laurent's imported explicit two-logarithm theorem | Coprime rows with 1<=u<n<2u and u>137500000000 | Corollary | corollary | `family:sparse-cap-complexity-exclusion` | RBN-R8.6 and RBN-R9.2 specialize with s_Q=3 and H_Q=2; exact rational logarithm bounds and monotonicity close the displayed threshold |
| [RE-R1](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r1--cyclic-obstruction-and-canonical-carry-class) | pilot | Proved | Every positive-D rooted word with 1<=u<n | Retained separate | independent IA code required | `IA-R1` | T1 and RE-R5 identify the physical and mechanical obstruction classes on the legal-bridge overlap; Section 13 preserves the full rooted-word scope |
| [RE-R2](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r2--integral-splitting-of-triangular-monodromy) | pilot | Proved | Every positive-D rooted word with 1<=u<n | Retained separate | independent IA code required | `IA-R1` | Section 13 retains filtered integral splitting as a distinct realization with the same exact vanishing criterion |
| [RE-R3](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r3--lifted-determinant-height-and-crf-r47-character) | pilot | Proved | Every legal canonical bridge; arithmetic criterion in coprime rows | Equivalent realization | absorbed | `IA-R2` | RE-R3 proves h_t=r_t+uL_t and identifies the CRF-R47 Laurent character including the unit 3^(u-1) |
| [RE-R4](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r4--exact-coprime-arithmetic-quotient-and-legal-relation-lattices) | pilot | Proved | Every coprime positive-D row | Retained separate | independent IA code required | `IA-R1` | T7 proves the exact d=1 quotient identification; the finite-support relation lattices remain a separate refinement |
| [RE-R5](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r5--integral-odd-phase-elimination-and-weighted-green-gauge) | pilot | Proved | Every legal canonical bridge rooted at an odd step | Equivalent realization | absorbed | `IA-R2` | RE-R5 proves integral gap elimination and recovers the CRF-R35 Green equation and characters |
| [RE-R6](../../../../docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md#re-r6--master-class-level-unification-and-representative-boundary) | pilot | Proved | From RE-R1--RE-R5 and CRF-R47 | Retained separate | independent IA code required | `IA-R1` | Section 13 preserves its explicit class-versus-representative boundary |
| [RT-R1](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#2-rt-r1--functorial-cyclic-transfer-circuit) | pilot | Proved | Every nondegenerate cyclic dyadic and ternary transfer circuit | Imported unchanged | imported dependency | `IA-R1` | The source already states and proves the formalism-general contraction and Smith theorem |
| [RT-R10](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#11-rt-r10--interval-transfer-hull-and-positive-cost-exclusion) | wave-3 | Proved for every nonnegative cyclic transfer circuit with an exact positive-weight budget | Nonnegative cyclic transfer circuits with positive integer coefficients and exact positive weights | Corollary | corollary | `IA-R4` | The dyadic or ternary radius-one specialization is already in IA-R1 and IA-R4; RT-R10 directly proves the broader arbitrary-positive-coefficient all-radius extension |
| [RT-R11](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#12-rt-r11--first-exact-height-two-legal-loss-wall-crossing) | wave-3 | Computer-assisted proved on the declared reduced closest-row domain | Every reduced closest positive row with 2<=u_0<=306 with exhaustive short-code classification at (23 14) | Retained separate | independent IA code required | `IA-R3` | The exact finite theorem remains a named IA-R3 decoder companion and is not generalized by the symbolic closure family |
| [RT-R12](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#13-rt-r12--lifted-cylinder-seam-factorization) | wave-3 | Proved for legal reduced-block tuples with the full-modulus statement using the positive fixed-point interpretation | Legal reduced-block tuples and their integral cylinder lifts | Corollary | corollary | `IA-R3` | The IA-R3 noncoprime-sheet refinement retains constant-seam factorization gauge invariance and the exact zero-seam full-obstruction criterion |
| [RT-R13.1](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r131--universal-legal-carry-quantization) | wave-3 | Proved under the RT-R13 family status | Maximum-walk legal reduced blocks with z_0<u_0 in a constant-seam tuple | Corollary | corollary | `IA-R3` | The IA-R3 legal-sheet refinement retains the initial 11 cylinder residue and four-quantum carry law |
| [RT-R13.2](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r132--four-quantum-primitive-alternative) | wave-3 | Proved under the RT-R13 family status | Cofactor-closed tuples of maximum-walk legal reduced blocks with z_0<u_0 | Corollary | corollary | `IA-R3` | The IA-R3 legal-sheet refinement retains the proper-power versus four-quantum oscillation alternative |
| [RT-R13.3](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r133--exact-legal-envelope) | wave-3 | Proved under the RT-R13 family status | Maximum-walk legal reduced bridges with z_0<u_0 under a declared height cap | Corollary | corollary | `IA-R3` | The IA-R3 legal-sheet refinement retains the exact coordinatewise legal envelope exclusion gate and {-4 0 4} first-survivor carry alphabet |
| [RT-R13.4](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r134--positive-lift-ceiling) | wave-3 | Proved under the RT-R13 family status with basin corollary conditional on imported verification | Positive full integer gluing of legal reduced blocks | Corollary | corollary | `IA-R3` | The IA-R3 legal-sheet refinement retains the lift ceiling coordinate bound and imported-basin exclusion |
| [RT-R14](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#15-rt-r14--early-divergence-and-the-finite-lifted-cylinder-graph) | wave-3 | Proved for bounded-height legal reduced blocks satisfying the constant-seam equations | Bounded-height legal reduced blocks on constant seams with full-gluing refinement | Corollary | corollary | `IA-R3` | The IA-R3 legal-sheet refinement retains exact first-difference valuation logarithmic early divergence and the deterministic finite partial map |
| [RT-R15](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#16-rt-r15--positive-top-layer-peel) | wave-3 | Proved identity under the CBR-R4 positive dense repayment | CBR-R4 positive dense repayment with its exact dyadic valuations | Retained separate | independent IA code required | `IA-R3` | The proved RT-R15.1--RT-R15.5 core remains a named IA-R3 repayment companion; conjectural absorption is excluded and recorded as IA-CJ1 |
| [RT-R2](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#3-rt-r2--twisted-sheet-knight-intertwiner-and-cyclic-quotient) | pilot | Proved | Every positive-D row | Imported unchanged | imported dependency | `IA-R1` | The source is the candidate all-row transfer algebra |
| [RT-R3](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#4-rt-r3--innerouter-green-factorization) | pilot | Proved | Every positive-D row in the RT sheet ring | Imported unchanged | imported dependency | `IA-R3` | The source is the candidate all-row repayment algebra |
| [RT-R4](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#5-rt-r4--split-two-boundary-complex-and-primewise-completeness) | pilot | Proved | Every positive-D row in the RT sheet ring | Imported unchanged | imported dependency | `IA-R2` | T8 records exact split reconstruction and T4 proves the d=1 CBR boundary normalization |
| [RT-R5](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#6-rt-r5--carry-completed-representative-transfer) | pilot | Proved | Legal bridges using WU-R4 and RT-R2 | Retained separate | independent IA code required | `IA-R2` | WU-R4 is outside the pilot and remains an explicit import |
| [RT-R6](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#7-rt-r6--augmentationcofactor-and-periodic-carry-structure) | pilot | Proved | Unrestricted integral sheet vectors | Imported unchanged | imported dependency | `IA-R3` | The source is the candidate noncoprime augmentation and cofactor algebra |
| [RT-R7](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#8-rt-r7--finite-pinlift-descent) | pilot | Proved | Bounded nonnegative cyclic dyadic and ternary circuits | Imported unchanged | imported dependency | `IA-R4` | The source is the candidate algorithmic descent master |
| [RT-R7.7](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r77--positive-crt-normalization-and-affine-digit-conjugacy) | pilot | Proved | Strictly positive integral solutions of bounded RT-R7 circuits | Imported unchanged | imported dependency | `IA-R4` | Proves the positive CRT normal form and exact affine conjugacy to RT-R7's nonnegative digits |
| [RT-R7.8](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r78--signed-defect-blocks-and-positive-cost-exclusion) | pilot | Proved | Strictly positive integral RT-R7 solutions with an exact positive-weight budget | Imported unchanged | imported dependency | `IA-R4` | Proves signed demands primitive zero-defect blocks and positive-cost exclusion |
| [RT-R7.9](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r79--two-sided-window-pins-and-cap-based-uniqueness) | pilot | Proved | Every RT-R7 circuit with uniqueness under a nonnegative coordinate cap | Imported unchanged | imported dependency | `IA-R4` | Proves exact multi-edge elimination two-sided CRT refinement and cap-based uniqueness |
| [RT-R8](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#9-rt-r8--sheet-boundary-is-the-crf-block-defect-derivative) | pilot | Proved | The CRF-R48 concatenated reduced-block domain | Equivalent realization | absorbed | `IA-R2` | RT-R8.1--RT-R8.2 prove the coefficient and weighted-loss derivative identities |
| [RT-R9.1](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r91--affine-sheet-potential-normal-form) | wave-3 | Proved under the RT-R9 family status | Every integral block-defect vector satisfying the RT-R6 cofactor criterion | Corollary | corollary | `IA-R3` | The IA-R3 noncoprime-sheet refinement retains the affine sheet-potential normal form and exact gauge ambiguity |
| [RT-R9.2](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r92--quantized-sheet-work-and-oscillation) | wave-3 | Proved under the RT-R9 family status | Every affine sheet-potential representation from RT-R9.1 | Corollary | corollary | `IA-R3` | The IA-R3 refinement retains the exact work identity oscillation wall and binary-cut equality case |
| [RT-R9.3](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r93--boundary-work-and-binary-cut-localization) | wave-3 | Proved in the RT-R8 concatenated legal-block domain | RT-R8 concatenated legal reduced blocks whose defect vector satisfies RT-R9.1 | Corollary | corollary | `IA-R3` | The IA-R3 refinement imports IA-R2.9 and retains boundary work superlevel localization and the oriented sheet chord |
| [RT-R9.4](../../../../docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md#rt-r94--bounded-carry-and-exact-short-decoder) | wave-3 | Proved under the RT-R9 family status | Height-capped cofactor-admissible legal reduced blocks with the displayed short-code inequality | Corollary | corollary | `IA-R3` | The IA-R3 legal-sheet refinement retains the carry cap centered-code decoder potential integration and constant-intercept test |
| [SP-N1](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-n1--corrected-floor-phase-valuation) | wave-13 | Falsified historical claim with corrected theorem proved | Every corrected SP-R17 Beatty expansion | Corollary | corollary | `family:selector-alignment-arithmetic` | SP-R17's q_0=0 contribution is odd and every later contribution is even, so X is odd and v_2(X)=0; the older positive-valuation claim is false |
| [SP-R1](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r1--triangular-address-recurrence-and-zero-tail-equivalence) | wave-12 | Proved | Every rooted binary word and every prefix address | Retained separate | independent IA code required | `family:parity-cylinder-shadow` | One-bit parity-cylinder lifting gives the unique least binary entrance residue and the triangular address-bit recurrence; binary expansion then makes a linear cap equivalent to an exact zero tail |
| [SP-R10](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r10--exact-l1b-branch-partition) | wave-12 | Proved exhaustive split with no exclusion theorem | The frozen L1B routing predicates | Historical or diagnostic only | historical reference | none | Successive applications of the law of excluded middle partition the former proof search but impose no mathematical restriction and have no live IA dependency |
| [SP-R11](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r11--same-branch-cancellation) | wave-12 | Proved local identity | Every local V-step comparison in which both profiles traverse the same branch word | Corollary | corollary | `family:affine-cycle-foundations` | CC-R1 exact affine composition gives the same inhomogeneous term for identical branch words, so subtraction cancels it and only branch mismatches contribute |
| [SP-R12](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r12--local-shifted-margin-lemma) | wave-12 | Proved under the displayed local transition tables | Consecutive suffix of length at least two with positive slopes, nonnegative AB heights, nonempty gate interval, K<(1-M)/2, and both exact transition tables | Retained separate | independent IA code required | `family:centered-damage-localization` | Monotonicity reduces the margin to the upper-contact endpoint; the exact forward or backward transition at a contact forces an adjacent excess above K |
| [SP-R13](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r13--selector-alignment-equivalence) | wave-13 | Proved equivalence | Every one-residue active-window selector cell satisfying the displayed setup | Retained separate | independent IA code required | `family:selector-alignment-arithmetic` | Backward parametrization from the active-cell endpoint proves harmful-middle emptiness exactly equivalent to the offset inequality tau_p>=W_p |
| [SP-R14](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r14--floor-phase-normal-form) | wave-13 | Proved | The exact AB floor-minimum phase under the selector setup | Corollary | corollary | `family:selector-alignment-arithmetic` | Specializing SP-R13's active cell and entrance congruence at p* reduces emptiness to the exact residue threshold T>=L |
| [SP-R15](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r15--top-interval-and-defect-residue-forms) | wave-13 | Proved | The SP-R14 floor phase with h<M for the top-interval form | Corollary | corollary | `family:selector-alignment-arithmetic` | Expanding the modular wrap in T=[X+h]_M and using 3^u=-D mod M gives the equivalent top interval and defect-residue equations |
| [SP-R16](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r16--no-wrap-lemma) | wave-13 | Proved | Every SP-R14 floor phase with X+h<M | Corollary | corollary | `family:selector-alignment-arithmetic` | The no-wrap equality T=X+h and the elementary bound L<=h show that selector failure requires modular wrap |
| [SP-R17](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r17--corrected-beatty-formula) | wave-13 | Proved | Every mechanical floor-phase numerator reduced modulo 2^ell | Retained separate | independent IA code required | `family:selector-alignment-arithmetic` | Expanding the mechanical numerator at the corrected Beatty support positions gives the exact dyadic residue formula; the q_0=0 term proves X odd |
| [SP-R18](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r18--christoffel-concatenation-recurrence) | wave-13 | Proved for X only | Every Christoffel concatenation at a fixed reduction depth ell | Corollary | corollary | `family:selector-alignment-arithmetic` | Splitting SP-R17's Beatty-supported numerator into the first factor and shifted second factor gives the displayed X recurrence |
| [SP-R19](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r19--dm-criterion) | wave-13 | Proved equivalence | Every positive-D row at its AB floor-minimum phase | Corollary | corollary | `family:selector-alignment-arithmetic` | Dividing D<2^(n-p*) by 2^n and using D/2^n=1-2^(-epsilon) gives the exact p* threshold |
| [SP-R2](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r2--zero-tail-integer-itinerary) | wave-12 | Proved | Every zero-address suffix supplied by SP-R1 | Corollary | corollary | `family:parity-cylinder-shadow` | SP-R1 makes every high address correction zero, so the triangular quotient is exactly the ordinary accelerated integer itinerary on the suffix |
| [SP-R20](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r20--hensel-one-candidate-reduction) | wave-13 | Proved intrinsic congruence reduction | Every m>=1, 1<=H<2^m, odd 3^u, and integer numerator N | Retained separate | independent IA code required | `family:dyadic-deficit-arithmetic` | Reduction modulo 2^ceil(log_2(H+1)) leaves at most one deficit e in [1,H], and full depth is exactly the displayed valuation test |
| [SP-R21](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r21--backward-deficit-ray) | wave-13 | Proved | Every dyadic deficit residue E_u=e<=H and backward shift r satisfying 3^r e<2^m | Corollary | corollary | `family:dyadic-deficit-arithmetic` | Multiplication of the defining congruence by 3^r and the no-wrap size hypothesis give E_(u-r)=3^r e |
| [SP-R22](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r22--forbidden-discrete-log-set) | wave-13 | Proved in the displayed subgroup domain | Every m>=3 with odd N and odd deficits 1<=e<=H | Retained separate | independent IA code required | `family:dyadic-deficit-arithmetic` | A fixed-deficit congruence is solvable exactly when -Ne^(-1) lies in the cyclic subgroup generated by 3; the subgroup isomorphism then gives the unique exponent class modulo 2^(m-2) |
| [SP-R23](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r23--ldm-sufficient-exclusion) | wave-13 | Proved sufficient lemma | The SP-R15 floor phase under D<M, LD<=M, and r nonzero | Historical or diagnostic only | historical reference | none | The residue comparison is valid but closed none of the tested theorem-scope rows, is not a live dependency, and is explicitly not a primary route |
| [SP-R24](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r24--signed-window-equivalence) | wave-14 | Proved under the explicit positive-D setup and small-window hypothesis | Every floor phase with M=2^m, L>=1, and L-1<M/2 | Corollary | corollary | `family:selector-alignment-arithmetic` | SP-R15 turns failure into r+sD=0 mod M; multiplication by the odd inverse D^(-1) and passage to the unique signed representative gives eta_m^(+-) in [-L+1,0] |
| [SP-R25](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r25--terminal-beatty-decomposition) | wave-14 | Proved exact decomposition | Every corrected Beatty prefix split at its terminal active support index J | Corollary | corollary | `family:terminal-carry-dynamics` | Splitting SP-R17's corrected Beatty sum at q_J gives the lower residue a_J plus one shifted high carry 2^(q_J)kappa_J |
| [SP-R26](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r26--exact-prefix-carry-transition) | wave-14 | Proved exact recurrence | Every terminal Beatty prefix step with support gap g in {1,2} | Retained separate | independent IA code required | `family:terminal-carry-dynamics` | Euclidean division of the old prefix at the new support depth and subtraction of the new inverse-power block give the exact beta and kappa recurrence |
| [SP-R27](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r27--boundary-pair-localization-and-suffix-forcing) | wave-14 | Proved exact | Every SP-R24--SP-R26 terminal system | Retained separate | independent IA code required | `family:terminal-carry-dynamics` | The low-residue and complement update formulas show danger can occur only at the zero or top terminal boundary pair and force all subsequent active blocks to the corresponding extreme |
| [SP-R28](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r28--symbolic-finite-state-descent-certificate) | wave-14 | Computer-assisted proved over the exact certified finite language | The 19 positive-D canonical convergent rows with 4<=n<=10000, observed Beatty-factor language, 12 state bits, certificate bound 12, both branches, and declared terminal radius | Corollary | corollary | `family:finite-terminal-certificate` | The extracted 26-node bad subgraph has seven rank-decreasing edges and no bad cycle; the deterministic checker verifies the exact JSON certificate and rejected-edge boundary |
| [SP-R29](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r29--finite-terminal-boundary-exclusion) | wave-14 | Computer-assisted proved in the exact SP-R28 scope | The 19 positive-D canonical convergent rows in the SP-R28 certificate with 4<=n<=10000 | Retained separate | independent IA code required | `family:finite-terminal-certificate` | SP-R24--SP-R27 reduce a selector hit to the two terminal boundary flags; the exact row verifier checks both flags vanish and validates every SP-R28 scope parameter row by row |
| [SP-R3](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r3--suffix-residue-and-singleton-upgrade) | wave-12 | Proved | Every binary suffix; equality additionally assumes R<2^B and suffix length L>2B | Corollary | corollary | `family:parity-cylinder-shadow` | One-bit lifting gives the suffix residue class; SP-R2 and the elementary q_B<2^(2B)<2^L bound select its unique least representative |
| [SP-R30](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r30--transport-collapse-identity) | wave-15 | Proved identity | Every displayed affine transport from an AB phase to the entrance coordinate | Corollary | corollary | `family:selector-contact-algebra` | Solving the exact affine transport equation for its inhomogeneous term collapses every endpoint residual to the common entrance, slope, and centered height |
| [SP-R31](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r31--primary-floor-d1-and-harmless-ties) | wave-15 | Proved for the exact floor-minimum primary phase | Every exact AB floor-minimum primary phase; the finite floor-gate front is external | Corollary | corollary | `family:selector-contact-algebra` | SP-R30 with primary height zero makes every order and center competitor residual nonnegative; a second zero-height phase has the same rational cap and floor |
| [SP-R32](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r32--cap-contact-height-identity) | wave-15 | Proved identity | Every displayed positive-D cap contact setup | Corollary | corollary | `family:selector-contact-algebra` | Direct substitution of the affine phase coordinate and rho_A^min=Dm_A factors the cap polynomial as a positive scalar times q_p(Y_b)-m_A |
| [SP-R33](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r33--singleton-range-right-side-exclusion) | wave-15 | Proved under the one-window hypotheses | Every entrance and active cell lying in one fundamental interval [0 M) | Corollary | corollary | `family:selector-contact-algebra` | Ordinary order in the fundamental interval makes Y_b>beta imply the exact complementary distance and exclusion from the active cell |
| [SP-R34](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r34--p-side-interval-equivalence) | wave-15 | Proved equivalence | Every SP-R33 one-window setup with N=d beta+s and 0<=s<d | Corollary | corollary | `family:selector-contact-algebra` | Multiplying the circular offset by d and retaining the exact remainder converts interval exclusion to the cap-residue interval |
| [SP-R35](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r35--two-contact-elimination-identity) | wave-15 | Proved identity | Every pair of displayed cap contacts sharing one entrance | Corollary | corollary | `family:selector-contact-algebra` | Multiplication by the opposite dyadic factors and subtraction eliminate the common entrance and give the exact Xi identity |
| [SP-R36](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r36--negative-reset-exit) | wave-15 | Proved conditional on the displayed floor-loss hypothesis | A small positive contact whose last mismatch is a negative reset, followed by a same-branch segment, under m_A-m(w)<=K_Delta m_A/n | Retained separate | independent IA code required | `family:selector-reset-geometry` | Reversing the signed-kernel recurrence at the last negative reset and converting the profile gap to centered damage gives G_A^->2/3-K_Delta/n |
| [SP-R37](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md#sp-r37--positive-reset-shield-identity) | wave-15 | Proved identity and conditional bound | A small positive contact whose last mismatch is a positive reset and intervening segment is same-branch; the bound additionally assumes the displayed transport and sigma estimates | Retained separate | independent IA code required | `family:selector-reset-geometry` | Homogeneous transport of sigma back to the positive reset gives the exact shield identity; the declared lower transport and upper contact bounds yield the explicit entrance gap |
| [SP-R4](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r4--affine-zero-address-suffix) | wave-12 | Proved | Every zero-address suffix | Corollary | corollary | `family:parity-cylinder-shadow` | SP-R2 puts the rational profile and integer shadow through the same affine branch composition; subtracting gives the homogeneous difference formula |
| [SP-R5](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r5--global-shadow-and-integral-lift) | wave-12 | Proved | Every rooted positive-D word; the lift quantization assumes a positive integral fixed coordinate | Retained separate | independent IA code required | `family:parity-cylinder-shadow` | The affine fixed-point identity gives the exact global shadow decomposition; parity-cylinder uniqueness quantizes an integral coordinate as R+2^n k and the shadow defect as Dk |
| [SP-R6](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r6--centered-stability-cell-fence) | wave-12 | Proved | Every candidate satisfying the displayed normalized floor and centered-gap bounds | Corollary | corollary | `family:centered-damage-localization` | Expanding the definition of the centered damage G_A^- and adding the assumed floor bound gives the pointwise fence |
| [SP-R7](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r7--pullback-fence) | wave-12 | Proved | Every profile satisfying SP-R6 | Corollary | corollary | `family:centered-damage-localization` | Substitution of SP-R5 into the SP-R6 pointwise fence and division by the positive homogeneous multiplier gives the maximum pullback threshold |
| [SP-R8](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r8--witness-implies-centered-damage) | wave-12 | Proved | Every candidate with the displayed floor lower bound and one upper witness | Corollary | corollary | `family:centered-damage-localization` | The witness upper bound and the floor lower bound give the displayed height deficit directly from the definition of G_A^- |
| [SP-R9](../../../../docs/research/integer-admissibility/selector-phase/selector-phase-results.md#sp-r9--explicit-low-entry-supply-for-linear-caps) | wave-12 | Proved for fixed linear caps | Every integer-cycle candidate once 0.211 n^14.3 < 2^(alpha n); explicitly every n>=505 for the quarter cap | Corollary | corollary | `family:canonical-root-low-entry` | The Rhin bound gives m_A<0.211 n^14.3; CRF-F8 repeats this argument at the canonical maximum-walk root and therefore implies the minimum-root low-entry and zero-tail statement |
| [WFE-W1](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w1--exact-dyadic-bridge-mass-ceiling) | wave-7 | Proved from CRF-R35--CRF-R36 | Every legal canonical bridge in the positive-D AB strip | Corollary | corollary | `family:green-floor-geometry` | CRF-R36 gives the Green probability measure; WFE-W8 identifies its exact canonical weights and proves a strictly sharper row coefficient while retaining WFE-W1's exact floor comparison |
| [WFE-W10](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w10--plateau-compression-and-the-block-to-dyadic-bridge) | wave-7 | Proved | Every legal canonical bridge in the positive-D AB strip; k is the cyclic one-run count | Retained separate | independent IA code required | `family:green-floor-geometry` | Exact geometric summation on the k staircase plateaux gives the weighted identity and Q2<4k, linking block count to dyadic mass |
| [WFE-W2](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w2--low-height-mass-identity) | wave-7 | Proved | Every nonnegative integral bridge-height profile | Corollary | corollary | `family:green-floor-geometry` | The geometric layer-cake identity is the unweighted specialization used by the canonical low-height localization member and directly supplies WFE-W6 |
| [WFE-W3](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w3--exact-two-block-necklace-floor) | wave-7 | Proved | Every positive-denominator necklace with two positive one-runs and two positive zero-runs | Corollary | corollary | `family:green-floor-geometry` | The exact cyclic block-boundary numerator formula used in WFE-W5 specializes at k=2 to the two displayed R expressions; monotonicity along runs restricts the minimum to those two boundaries |
| [WFE-W4](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w4--uniform-two-block-floor-ceiling) | wave-7 | Proved from WFE-W3 and the mechanical weight bound | Every positive-denominator two-block necklace; relative bound in the AB strip | Corollary | corollary | `family:green-floor-geometry` | WFE-W5 at k=2 gives S_2(Lambda)=1+sqrt(Lambda) and exactly the displayed absolute and relative ceilings |
| [WFE-W5](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w5--cyclic-block-count-ceiling) | wave-7 | Proved | Every positive-denominator necklace with k>=1 positive cyclic one-runs; relative bound in the AB strip | Retained separate | independent IA code required | `family:green-floor-geometry` | The centered log-prefix root selection proves the exact block-boundary formula and the S_k(Lambda) ceiling for arbitrary k |
| [WFE-W6](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w6--few-low-contact-bridge-ceiling) | wave-7 | Proved from WFE-W1--WFE-W2 | Every legal canonical AB-strip bridge with at most B phases below height H | Corollary | corollary | `family:green-floor-geometry` | WFE-W2 bounds Q2 from the low-contact hypothesis and the stronger WFE-W8 ceiling gives the floor conclusion |
| [WFE-W7](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w7--exact-clumped-endpoint) | wave-7 | Imported proved | Every positive-denominator clumped necklace 1^u 0^z | Corollary | corollary | `family:green-floor-geometry` | The exact block-boundary formula underlying WFE-W5 at k=1 gives rho_min=3^u-2^u; factoring numerator and denominator gives the stable logarithmic expression |
| [WFE-W8](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w8--exact-canonical-root-green-measure-and-sharpened-dyadic-ceiling) | wave-7 | Proved from CRF-R36 | Every legal canonical bridge in the positive-D AB strip | Retained separate | independent IA code required | `family:green-floor-geometry` | CRF-R36's transport formula identifies pi_0 with normalized mechanical weights; the gcd-sensitive atom bound yields the sharp c_u_z coefficient and strengthened dyadic ceiling |
| [WFE-W9](../../../../docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md#wfe-w9--exact-weighted-low-height-localization) | wave-7 | Proved from WFE-W8 | Every legal canonical bridge in the positive-D AB strip with the WFE-W8 canonical Green measure | Retained separate | independent IA code required | `family:green-floor-geometry` | Weighted layer-cake decomposition gives both the forward floor ceiling and converse contact-mass lower bound, with the exact largest-atom finite-row refinement |
| [WU-R1](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r1--universal-integral-lift-gap) | wave-20 | Proved | Every cyclic rooted word on a positive-denominator row | Retained separate | independent IA code required | `family:integral-lift-rigidity` | Nearest-nonnegative-integer errors below one fifth obey the homogeneous cyclic lift recurrence and must vanish because the one-period multiplier is below one, giving the universal nonintegral gap |
| [WU-R10](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r10--first-lift-overflow-rigidity) | wave-21 | Proved on the positive integral branch | Every phase transition of a positive integral fixed profile in canonical least-residue coordinates | Retained separate | independent IA code required | `family:terminal-overflow-geometry` | The exact integral lift recurrence and branch-specific carry alphabet force the unique first-overflow transition and give the complete quantized zero- and odd-step skew product |
| [WU-R11](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r11--terminal-overflow-forces-macroscopic-bridge-loss) | wave-21 | Proved for a hypothetical nontrivial positive integer cycle in the IA AB strip with n>=505 | Every hypothetical nontrivial positive integer cycle in the IA AB strip with n>=505 having a positive lift after the quarter-tail cut | Retained separate | independent IA code required | `family:terminal-overflow-geometry` | CRF-F8 supplies quarter-tail lift zero, WU-R10 makes the first later overflow macroscopically large, and exact odd-step transport plus positive bridge weights converts it to an explicit height rise and loss fraction |
| [WU-R12](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r12--high-return-carry-free-suffix-and-prefix-localization) | wave-21 | Proved under the hypotheses of WU-R11 | Every WU-R11 cycle candidate whose relative rooted numerator exceeds the displayed loss threshold | Corollary | corollary | `family:terminal-overflow-geometry` | The contrapositive of WU-R11 eliminates terminal overflow; nonnegative integral lifts and WU-R10 then force a zero-lift zero-carry suffix and the exact closing-prefix source and excursion rules |
| [WU-R13](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r13--first-loss-mechanical-address-localization) | wave-22 | Proved for a hypothetical nontrivial positive integer cycle in the IA AB strip with n>=505 | Every hypothetical nontrivial positive integer cycle in the IA AB strip with n>=505 whose first-loss cylinder depth e is at least B=ceil(n/4) | Corollary | corollary | `family:first-loss-cylinder-localization` | CRF-R17 pins the candidate to the mechanical residue modulo 2^e and CRF-F8 places its least representative below 2^B; uniqueness immediately fixes the address through depth e and gives e<=tau_B |
| [WU-R14](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r14--forced-completion-of-the-late-depth-branch) | wave-22 | Proved under WU-R13's hypotheses | Every WU-R13 late-depth candidate after splitting at B=ceil(n/4) | Corollary | corollary | `family:first-loss-cylinder-localization` | WU-R13 fixes the mechanical prefix and CRF-F8 pins the suffix entrance; parity-cylinder uniqueness leaves either no continuation or one deterministic itinerary whose row count, root, defect depth, and return can be checked exactly |
| [WU-R15](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r15--ascent-weighted-terminal-overflow-wall) | wave-22 | Proved under WU-R11's hypotheses | Every WU-R11 bridge ascent and terminal overflow; the cycle exclusion additionally uses the imported verified basin | Retained separate | independent IA code required | `family:ascent-weighted-overflow` | Exact mechanical residue classes give a uniform lower weight for ascent phases, strengthening the generic minimum-weight loss bound and yielding the ln(3)/3 near-critical overflow constant |
| [WU-R16](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r16--hensel-quotient-and-first-loss-window) | wave-22 | Proved under WU-R13's setup | Every WU-R13 mechanical quarter-prefix and late-depth candidate | Retained separate | independent IA code required | `family:first-loss-cylinder-localization` | The exact Hensel quotient valuation equals the mechanical address continuation length; affine prefix transport gives the dual endpoint valuation and converts e<=tau_B into an explicit first-loss phase interval and count |
| [WU-R17](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r17--first-loss-prefix-weight-and-binary-to-ternary-transport) | wave-22 | Proved under the CRF-R17 first-loss, exact-cycle, and CRF-F8 selected-root low-entry hypotheses | Every exact candidate with the stated first-loss cylinder and selected-root cap; continuation cells use a fixed compatible binary word V | Retained separate | independent IA code required | `family:first-loss-cylinder-localization` | First-defect legality fixes the prefix odd count; the dyadic cylinder parameter then transports to an exact ternary arithmetic progression, with each continuation selecting one finite congruence cell |
| [WU-R18](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r18--exact-partial-closure-budget-comparison-and-mechanical-bound) | wave-22 | Exact comparison proved for every positive-D prefix with positive cylinder residue; mechanical bounds proved for the displayed lower-mechanical prefix | Every positive-D prefix cylinder with R>0 for the exact comparison and every displayed lower-mechanical prefix for the bounds | Retained separate | independent IA code required | `family:partial-closure-budget` | The affine prefix identity turns budget minus row excess into an exact integer cross comparison; mechanical positions give sharp and coarse residue bounds, while an exact returning suffix gives additive complementary budgets |
| [WU-R19](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r19--global-phasewise-lift-zero-and-carry-free-reduction) | wave-22 | Proved for every hypothetical positive integer cycle with n>=505 | Every hypothetical positive integer cycle with n>=505 at the CRF-F8 canonical root and all of its cyclic phases | Retained separate | independent IA code required | `family:global-carry-free-cycle-reduction` | CRF-F8's quarter-cap root and a uniform branch-growth estimate keep every physical coordinate below 2^n; integrality then identifies every coordinate with its least cylinder residue and annihilates all phase and gap carries |
| [WU-R2](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r2--uniform-integral-return-quality-threshold) | wave-20 | Proved from WU-R1 | Every cyclic rooted word on a positive-denominator row with the displayed orbit-wide minimum quality | Corollary | corollary | `family:integral-lift-rigidity` | WU-R1 supplies a phase with defect at least D/5 for every nonintegral profile; the universal numerator bound converts this directly to the stated quality threshold by contraposition |
| [WU-R20](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r20--reciprocal-quarter-cylinder-contact) | wave-22 | Proved from CRF-F8 for every hypothetical positive integer cycle with n>=505 | Every hypothetical positive integer cycle with n>=505 split at B=ceil(n/4) at the CRF-F8 canonical root | Corollary | corollary | `family:reciprocal-cylinder-contact` | CRF-F8 places the root and suffix entrance in their least cylinder ranges; exact return therefore identifies the prefix and suffix as reciprocal cylinder pairs and forces both CRF-R24 composition lifts to zero |
| [WU-R3](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r3--phase-source-and-gap-source-identities) | wave-20 | Proved | Every positive-denominator cyclic word; the gap-compressed identity uses the canonical maximum-walk bridge coordinates | Corollary | corollary | `family:canonical-carry-compression` | Iteration of RE-R1's phase carry recurrence gives its explicit scalar carry coordinate, and grouping one odd step with its zero gap rewrites the same coordinate in canonical bridge weights |
| [WU-R4](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r4--local-gap-carry-recurrence-and-alphabet) | wave-20 | Proved | Every odd gap of every cyclic word in canonical least-residue coordinates | Retained separate | independent IA code required | `family:canonical-carry-compression` | Exact iteration across an odd step and its zero gap yields the compressed recurrence; the branch carry alphabets give its sharp interval and the rigid negative-digit alternatives |
| [WU-R5](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r5--explicit-canonical-lift-zero-and-weighted-balance) | wave-20 | Proved from the explicit Rhin two-logarithm import and the canonical AB envelope | Every positive-denominator row for the envelope; integer-cycle conclusions use the canonical maximum-walk root and n>=91 or n>=505 as displayed | Retained separate | independent IA code required | `family:canonical-root-lift-zero` | The explicit polynomial AB envelope gives exact lift-zero on the canonical integer candidate, and WU-R3 then converts it into a probability-weighted compressed-carry balance with explicit full- and quarter-cap onsets |
| [WU-R6](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r6--negative-carry-address-threshold) | wave-20 | Proved from WU-R4 | Every negative compressed carry; the mass conclusions additionally assume WU-R5 weighted balance | Corollary | corollary | `family:canonical-carry-compression` | WU-R4 and nonnegativity of the next residue give the address threshold, while its two-valued negative alphabet and weighted balance give the positive-versus-negative mass inequalities |
| [WU-R7](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r7--signed-carry--knight-summation-by-parts) | wave-20 | Proved for gcd(n u)=1 | Every coprime positive-denominator cyclic word with its linked canonical carry and bridge data | Corollary | corollary | `family:carry-knight-translation` | Knight-weighted summation of RE-R1's carry recurrence telescopes, and odd-gap grouping gives the projective compressed form; combined with CRF-R47 it transfers rather than strengthens the existing admissibility gate |
| [WU-R8](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r8--exact-minimum-root-locking-threshold) | wave-21 | Proved for a hypothetical positive integer cycle with u>=2 | Every hypothetical positive integer cycle with u>=2 satisfying the exact or displayed sufficient minimum-coordinate threshold | Retained separate | independent IA code required | `family:minimum-root-locking` | Exact orbit multiplication bounds any failure of the maximum-walk inequalities; the row gap and gcd spacing produce explicit thresholds forcing the minimum-coordinate root to equal the canonical minimum-numerator maximum-walk root |
| [WU-R9](../../../../docs/research/integer-admissibility/wall-unification/wall-unification-results.md#wu-r9--exact-green-to-carry-change-of-measure) | wave-21 | Proved | Every canonical legal bridge with its Green weights; lift-zero equivalence additionally uses WU-R5 | Corollary | corollary | `family:green-carry-interface` | Substitution of the normalized mechanical Green weights and dyadic bridge tilt gives the exact Radon–Nikodym formula; WU-R5 balance becomes its unnormalized Green form |

## Canonical-To-Source View

### `IA-R1`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-F3 | Equivalent realization | absorbed | Foundation |
| ML-R4 | Equivalent realization | absorbed | Foundation |
| ML-R6 | Equivalent realization | absorbed | Translation |
| RE-R1 | Retained separate | independent IA code required | Foundation |
| RE-R2 | Retained separate | independent IA code required | Representative refinement |
| RE-R4 | Retained separate | independent IA code required | Foundation |
| RE-R6 | Retained separate | independent IA code required | Negative boundary |
| RT-R1 | Imported unchanged | imported dependency | Foundation |
| RT-R2 | Imported unchanged | imported dependency | Foundation |

### `IA-R2`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CBR-R2 | Retained separate | independent IA code required | Representative refinement |
| CBR-R3 | Retained separate | independent IA code required | Representative refinement |
| CRF-R1 | Corollary | corollary | Translation |
| CRF-R2 | Corollary | corollary | Representative refinement |
| CRF-R3 | Corollary | corollary | Exclusion corollary |
| CRF-R35 | Equivalent realization | absorbed | Representative refinement |
| CRF-R47 | Equivalent realization | absorbed | Translation |
| CRF-R50 | Corollary | corollary | Translation |
| CRF-R6 | Corollary | corollary | Translation |
| CRF-R8 | Corollary | corollary | Representative refinement |
| RE-R3 | Equivalent realization | absorbed | Translation |
| RE-R5 | Equivalent realization | absorbed | Translation |
| RT-R4 | Imported unchanged | imported dependency | Translation |
| RT-R5 | Retained separate | independent IA code required | Representative refinement |
| RT-R8 | Equivalent realization | absorbed | Translation |

### `IA-R3`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CBR-R4 | Retained separate | independent IA code required | Representative refinement |
| CRF-R42 | Corollary | corollary | Exclusion corollary |
| CRF-R46 | Corollary | corollary | Foundation |
| CRF-R48 | Retained separate | independent IA code required | Representative refinement |
| CRF-R49 | Corollary | corollary | Exclusion corollary |
| CRF-R53 | Corollary | corollary | Representative refinement |
| RBN-R12d | Negative boundary | independent IA code required | Negative boundary |
| RBN-R7 | Imported unchanged | imported dependency | Foundation |
| RT-R11 | Retained separate | independent IA code required | Negative boundary |
| RT-R12 | Corollary | corollary | Translation |
| RT-R13.1 | Corollary | corollary | Representative refinement |
| RT-R13.2 | Corollary | corollary | Exclusion corollary |
| RT-R13.3 | Corollary | corollary | Exclusion corollary |
| RT-R13.4 | Corollary | corollary | Exclusion corollary |
| RT-R14 | Corollary | corollary | Representative refinement |
| RT-R15 | Retained separate | independent IA code required | Representative refinement |
| RT-R3 | Imported unchanged | imported dependency | Foundation |
| RT-R6 | Imported unchanged | imported dependency | Negative boundary |
| RT-R9.1 | Corollary | corollary | Foundation |
| RT-R9.2 | Corollary | corollary | Exclusion corollary |
| RT-R9.3 | Corollary | corollary | Exclusion corollary |
| RT-R9.4 | Corollary | corollary | Translation |

### `IA-R4`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CBR-R16.1 | Corollary | corollary | Translation |
| CBR-R16.2 | Corollary | corollary | Translation |
| CBR-R16.3 | Corollary | corollary | Representative refinement |
| CBR-R16.4 | Corollary | corollary | Exclusion corollary |
| CBR-R17.1 | Corollary | corollary | Exclusion corollary |
| CBR-R17.2 | Corollary | corollary | Representative refinement |
| CBR-R17.3 | Corollary | corollary | Exclusion corollary |
| CBR-R17.4 | Corollary | corollary | Negative boundary |
| CBR-R17.5 | Corollary | corollary | Translation |
| CBR-R17.6 | Corollary | corollary | Exclusion corollary |
| RT-R10 | Corollary | corollary | Exclusion corollary |
| RT-R7 | Imported unchanged | imported dependency | Foundation |
| RT-R7.7 | Imported unchanged | imported dependency | Translation |
| RT-R7.8 | Imported unchanged | imported dependency | Exclusion corollary |
| RT-R7.9 | Imported unchanged | imported dependency | Translation |

### `IA-R5`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CBR-C2 | Negative boundary | independent IA code required | Negative boundary |
| CBR-R13 | Retained separate | independent IA code required | Foundation |
| CBR-R14 | Retained separate | independent IA code required | Representative refinement |
| CBR-R18.1 | Corollary | corollary | Exclusion corollary |
| CBR-R18.2 | Corollary | corollary | Exclusion corollary |
| CBR-R18.3 | Retained separate | independent IA code required | Exclusion corollary |
| CBR-R18.4 | Retained separate | independent IA code required | Exclusion corollary |
| CBR-R18.5 | Corollary | corollary | Exclusion corollary |
| CBR-R19.1 | Corollary | corollary | Exclusion corollary |
| CBR-R19.2 | Corollary | corollary | Exclusion corollary |
| CBR-R19.3 | Corollary | corollary | Exclusion corollary |
| CBR-R19.4 | Corollary | corollary | Exclusion corollary |
| CBR-R5 | Retained separate | independent IA code required | Foundation |
| CBR-R6 | Retained separate | independent IA code required | Representative refinement |
| CBR-R7 | Corollary | corollary | Representative refinement |
| CBR-R8 | Retained separate | independent IA code required | Exclusion corollary |
| CBR-R9 | Retained separate | independent IA code required | Translation |

### `IA-R6`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CBR-R10 | Corollary | corollary | Foundation |
| CBR-R11 | Corollary | corollary | Representative refinement |
| CBR-R12 | Corollary | corollary | Exclusion corollary |
| CBR-R15 | Corollary | corollary | Exclusion corollary |

### `conjecture:IA-CJ2`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R21 | Conjectural only | conjecture registry | Open proof target |
| L2-R28 | Conjectural only | conjecture registry | Open proof target |

### `conjecture:IA-CJ3`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R27 | Conjectural only | conjecture registry | Open proof target |

### `family:ab-run-skeleton-bridge`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R26 | Retained separate | independent IA code required | Representative refinement |

### `family:affine-cycle-foundations`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| AB-R1 | Corollary | corollary | Representative refinement |
| CC-R1 | Retained separate | independent IA code required | Foundation |
| CC-R2 | Corollary | corollary | Translation |
| CC-R3 | Retained separate | independent IA code required | Foundation |
| CC-R4 | Corollary | corollary | Foundation |
| CC-R5 | Retained separate | independent IA code required | Foundation |
| CC-R6 | Corollary | corollary | Representative refinement |
| CC-R7 | Corollary | corollary | Representative refinement |
| CC-R7a | Corollary | corollary | Foundation |
| CC-R7b | Corollary | corollary | Representative refinement |
| CC-R8 | Corollary | corollary | Translation |
| CRF-F1 | Corollary | corollary | Foundation |
| CRF-F2 | Corollary | corollary | Foundation |
| L2-R3 | Corollary | corollary | Translation |
| ML-R1 | Corollary | corollary | Translation |
| ML-R2 | Corollary | corollary | Foundation |
| ML-R3 | Corollary | corollary | Foundation |
| ML-R5 | Corollary | corollary | Foundation |
| SP-R11 | Corollary | corollary | Translation |

### `family:architectural-negative-boundaries`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CBR-R1 | Negative boundary | independent IA code required | Architectural boundary |

### `family:ascent-weighted-overflow`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R15 | Retained separate | independent IA code required | Quantitative refinement |

### `family:canonical-carry-cocycle`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CG-R2 | Corollary | corollary | Translation |
| CG-R3 | Corollary | corollary | Representative refinement |
| CG-R4 | Corollary | corollary | Translation |

### `family:canonical-carry-compression`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R3 | Corollary | corollary | Translation |
| WU-R4 | Retained separate | independent IA code required | Representative refinement |
| WU-R6 | Corollary | corollary | Representative refinement |

### `family:canonical-root-lift-zero`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R5 | Retained separate | independent IA code required | Quantitative refinement |

### `family:canonical-root-low-entry`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-F8 | Retained separate | independent IA code required | Representative refinement |
| SP-R9 | Corollary | corollary | Representative refinement |

### `family:carry-knight-translation`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R7 | Corollary | corollary | Translation |

### `family:centered-damage-localization`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| SP-R12 | Retained separate | independent IA code required | Representative refinement |
| SP-R6 | Corollary | corollary | Representative refinement |
| SP-R7 | Corollary | corollary | Representative refinement |
| SP-R8 | Corollary | corollary | Representative refinement |

### `family:cf-small-determinant-classification`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L1-R10 | Retained separate | independent IA code required | Arithmetic refinement |

### `family:christoffel-rho-cylinder-residual`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-R28 | Retained separate | independent IA code required | Foundational algebra |
| CRF-R29 | Retained separate | independent IA code required | Exclusion theorem |
| CRF-R30 | Negative boundary | independent IA code required | Architectural boundary |
| CRF-R31 | Retained separate | independent IA code required | Arithmetic refinement |
| CRF-R33 | Retained separate | independent IA code required | Arithmetic refinement |

### `family:contact-cut-completion`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-R18 | Retained separate | independent IA code required | Representative refinement |
| CRF-R19 | Retained separate | independent IA code required | Quantitative refinement |

### `family:cycle-facing-support-budget`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-R32 | Retained separate | independent IA code required | Quantitative refinement |

### `family:determinant-ray-arrival`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L1-R8 | Corollary | corollary | Arithmetic refinement |
| L1-R9 | Retained separate | independent IA code required | Arithmetic refinement |

### `family:determinant-ray-geometry`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L1-R5 | Corollary | corollary | Representative refinement |
| L1-R6 | Corollary | corollary | Arithmetic refinement |
| L1-R7 | Retained separate | independent IA code required | Arithmetic refinement |

### `family:dual-rho-cylinder-address`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-R20 | Retained separate | independent IA code required | Foundational algebra |
| CRF-R21 | Corollary | corollary | Exclusion corollary |
| CRF-R22 | Retained separate | independent IA code required | Arithmetic refinement |
| CRF-R23 | Negative boundary | independent IA code required | Architectural boundary |

### `family:dyadic-deficit-arithmetic`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| SP-R20 | Retained separate | independent IA code required | Foundation |
| SP-R21 | Corollary | corollary | Translation |
| SP-R22 | Retained separate | independent IA code required | Exclusion corollary |

### `family:endpoint-root-clearance`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R29 | Retained separate | independent IA code required | Representative refinement |
| L2-R30 | Retained separate | independent IA code required | Exclusion corollary |
| L2-R31 | Retained separate | independent IA code required | Representative refinement |
| L2-R32 | Retained separate | independent IA code required | Representative refinement |
| L2-R33 | Retained separate | independent IA code required | Representative refinement |

### `family:external-cycle-length-bounds`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CB-R10 | Retained separate | independent IA code required | Exclusion corollary |
| CB-R11 | Retained separate | independent IA code required | Exclusion corollary |

### `family:finite-terminal-certificate`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| SP-R28 | Corollary | corollary | Exclusion corollary |
| SP-R29 | Retained separate | independent IA code required | Exclusion corollary |

### `family:first-loss-cylinder`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-R16 | Retained separate | independent IA code required | Representative refinement |
| CRF-R17 | Retained separate | independent IA code required | Arithmetic refinement |

### `family:first-loss-cylinder-localization`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R13 | Corollary | corollary | Representative refinement |
| WU-R14 | Corollary | corollary | Exclusion corollary |
| WU-R16 | Retained separate | independent IA code required | Arithmetic refinement |
| WU-R17 | Retained separate | independent IA code required | Representative refinement |

### `family:global-carry-free-cycle-reduction`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R19 | Retained separate | independent IA code required | Exclusion reduction |

### `family:green-carry-interface`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R9 | Corollary | corollary | Translation |

### `family:green-floor-geometry`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-R36 | Retained separate | independent IA code required | Foundation |
| WFE-W1 | Corollary | corollary | Exclusion corollary |
| WFE-W10 | Retained separate | independent IA code required | Translation |
| WFE-W2 | Corollary | corollary | Translation |
| WFE-W3 | Corollary | corollary | Translation |
| WFE-W4 | Corollary | corollary | Exclusion corollary |
| WFE-W5 | Retained separate | independent IA code required | Exclusion corollary |
| WFE-W6 | Corollary | corollary | Exclusion corollary |
| WFE-W7 | Corollary | corollary | Exclusion corollary |
| WFE-W8 | Retained separate | independent IA code required | Exclusion corollary |
| WFE-W9 | Retained separate | independent IA code required | Representative refinement |

### `family:integral-lift-rigidity`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R1 | Retained separate | independent IA code required | Quantitative refinement |
| WU-R2 | Corollary | corollary | Exclusion corollary |

### `family:integral-repayment`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| RBN-R12a | Retained separate | independent IA code required | Representative refinement |

### `family:mechanical-root-bridge-geometry`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-F4 | Retained separate | independent IA code required | Foundation |
| CRF-R10 | Retained separate | independent IA code required | Exclusion corollary |
| CRF-R11 | Retained separate | independent IA code required | Representative refinement |
| CRF-R4 | Corollary | corollary | Translation |
| CRF-R5 | Retained separate | independent IA code required | Representative refinement |
| CRF-R6a | Retained separate | independent IA code required | Representative refinement |
| CRF-R7 | Corollary | corollary | Exclusion corollary |

### `family:minimum-root-locking`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R8 | Retained separate | independent IA code required | Representative refinement |

### `family:mixed-radix-rho-cylinder-composition`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-R24 | Retained separate | independent IA code required | Foundational algebra |
| CRF-R25 | Corollary | corollary | Representative refinement |
| CRF-R26 | Retained separate | independent IA code required | Representative refinement |

### `family:parent-anchor-endpoint-interface`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L1-R11 | Retained separate | independent IA code required | Representative refinement |
| L1-R12 | Retained separate | independent IA code required | Representative refinement |
| L2-R1 | Corollary | corollary | Translation |
| L2-R2 | Corollary | corollary | Exclusion corollary |
| L2-R9 | Corollary | corollary | Translation |

### `family:parity-cylinder-shadow`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CG-R1 | Corollary | corollary | Foundation |
| SP-R1 | Retained separate | independent IA code required | Foundation |
| SP-R2 | Corollary | corollary | Representative refinement |
| SP-R3 | Corollary | corollary | Representative refinement |
| SP-R4 | Corollary | corollary | Translation |
| SP-R5 | Retained separate | independent IA code required | Representative refinement |

### `family:partial-closure-budget`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R18 | Retained separate | independent IA code required | Arithmetic refinement |

### `family:prime-local-norm-arithmetic`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| RBN-R3 | Retained separate | independent IA code required | Foundation |
| RBN-R4 | Corollary | corollary | Exclusion corollary |
| RBN-R5 | Retained separate | independent IA code required | Foundation |
| RBN-R6 | Negative boundary | independent IA code required | Negative boundary |

### `family:profile-clearance-obstruction`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R10 | Corollary | corollary | Translation |
| L2-R11 | Corollary | corollary | Exclusion corollary |
| L2-R6 | Retained separate | independent IA code required | Representative refinement |
| L2-R7 | Corollary | corollary | Translation |
| L2-R8 | Corollary | corollary | Translation |

### `family:profile-green-response`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R4 | Retained separate | independent IA code required | Representative refinement |
| L2-R4A | Retained separate | independent IA code required | Representative refinement |

### `family:rank-zero-singleton-exclusion`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| AB-R2 | Corollary | corollary | Foundation |
| AB-R3 | Corollary | corollary | Foundation |
| AB-R4 | Corollary | corollary | Foundation |
| AB-R5 | Imported unchanged | imported dependency | Foundation |
| AB-R6 | Imported unchanged | imported dependency | Foundation |
| AB-R7 | Imported unchanged | imported dependency | Foundation |
| AB-R8 | Imported unchanged | imported dependency | Foundation |
| CB-R8 | Imported unchanged | imported dependency | Exclusion corollary |
| CC-R11 | Imported unchanged | imported dependency | Foundation |
| CRF-F5 | Corollary | corollary | Foundation |
| CRF-F6 | Corollary | corollary | Representative refinement |
| CRF-F7 | Corollary | corollary | Exclusion corollary |
| CRF-F7.1 | Corollary | corollary | Exclusion corollary |
| CRF-R12 | Retained separate | independent IA code required | Representative refinement |
| CRF-R13 | Retained separate | independent IA code required | Representative refinement |
| CRF-R34 | Corollary | corollary | Translation |
| CRF-R37 | Corollary | corollary | Translation |
| CRF-R38 | Corollary | corollary | Translation |
| CRF-R39 | Corollary | corollary | Representative refinement |
| CRF-R40 | Corollary | corollary | Exclusion corollary |
| CRF-R41 | Corollary | corollary | Representative refinement |
| CRF-R43 | Corollary | corollary | Exclusion corollary |
| CRF-R44 | Corollary | corollary | Exclusion corollary |
| CRF-R45 | Corollary | corollary | Exclusion corollary |
| CRF-R9 | Corollary | corollary | Representative refinement |

### `family:reciprocal-cut-closure-geometry`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| RBN-R1 | Retained separate | independent IA code required | Representative refinement |
| RBN-R2 | Retained separate | independent IA code required | Representative refinement |

### `family:reciprocal-cylinder-contact`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R20 | Corollary | corollary | Translation |

### `family:reciprocal-repayment-representatives`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| RBN-R12b | Retained separate | independent IA code required | Representative refinement |
| RBN-R12c | Retained separate | independent IA code required | Exclusion corollary |

### `family:root-competition-wall`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-R14 | Corollary | corollary | Translation |
| CRF-R15 | Corollary | corollary | Exclusion corollary |

### `family:row-arithmetic-finite-bounds`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CB-R1 | Retained separate | independent IA code required | Foundation |
| CB-R2 | Corollary | corollary | Foundation |
| CB-R3 | Retained separate | independent IA code required | Exclusion corollary |
| CB-R4 | Corollary | corollary | Foundation |
| CB-R5 | Retained separate | independent IA code required | Foundation |
| CB-R6 | Retained separate | independent IA code required | Exclusion corollary |
| CB-R7 | Retained separate | independent IA code required | Exclusion corollary |
| CB-R9 | Negative boundary | independent IA code required | Negative boundary |
| L0.1 | Corollary | corollary | Translation |

### `family:run-skeleton-minimum`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R17 | Corollary | corollary | Translation |
| L2-R19 | Retained separate | independent IA code required | Representative refinement |
| L2-R20 | Corollary | corollary | Representative refinement |
| L2-R22 | Retained separate | independent IA code required | Representative refinement |
| L2-R23 | Corollary | corollary | Translation |
| L2-R24 | Retained separate | independent IA code required | Representative refinement |
| L2-R25 | Corollary | corollary | Translation |

### `family:selector-alignment-arithmetic`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| SP-N1 | Corollary | corollary | Negative boundary |
| SP-R13 | Retained separate | independent IA code required | Translation |
| SP-R14 | Corollary | corollary | Translation |
| SP-R15 | Corollary | corollary | Translation |
| SP-R16 | Corollary | corollary | Exclusion corollary |
| SP-R17 | Retained separate | independent IA code required | Foundation |
| SP-R18 | Corollary | corollary | Translation |
| SP-R19 | Corollary | corollary | Translation |
| SP-R24 | Corollary | corollary | Translation |

### `family:selector-contact-algebra`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| SP-R30 | Corollary | corollary | Translation |
| SP-R31 | Corollary | corollary | Representative refinement |
| SP-R32 | Corollary | corollary | Translation |
| SP-R33 | Corollary | corollary | Exclusion corollary |
| SP-R34 | Corollary | corollary | Translation |
| SP-R35 | Corollary | corollary | Translation |

### `family:selector-reset-geometry`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| SP-R36 | Retained separate | independent IA code required | Representative refinement |
| SP-R37 | Retained separate | independent IA code required | Representative refinement |

### `family:sparse-cap-complexity-exclusion`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CRF-R51 | Corollary | corollary | Translation |
| CRF-R52 | Corollary | corollary | Exclusion corollary |
| CRF-R54 | Corollary | corollary | Representative refinement |
| RBN-R10 | Corollary | corollary | Exclusion corollary |
| RBN-R11 | Retained separate | independent IA code required | Exclusion corollary |
| RBN-R8 | Retained separate | independent IA code required | Representative refinement |
| RBN-R8.6 | Corollary | corollary | Representative refinement |
| RBN-R9 | Retained separate | independent IA code required | Exclusion corollary |
| RBN-R9.5 | Corollary | corollary | Exclusion corollary |

### `family:sturmian-wall-geometry`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L1-R1 | Retained separate | independent IA code required | Foundational algebra |
| L1-R2 | Corollary | corollary | Translation |
| L1-R3 | Retained separate | independent IA code required | Representative refinement |
| L1-R4 | Retained separate | independent IA code required | Representative refinement |

### `family:terminal-carry-dynamics`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| SP-R25 | Corollary | corollary | Translation |
| SP-R26 | Retained separate | independent IA code required | Foundation |
| SP-R27 | Retained separate | independent IA code required | Representative refinement |

### `family:terminal-overflow-geometry`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| WU-R10 | Retained separate | independent IA code required | Representative refinement |
| WU-R11 | Retained separate | independent IA code required | Quantitative refinement |
| WU-R12 | Corollary | corollary | Representative refinement |

### `family:two-arc-green-factorization`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R12 | Retained separate | independent IA code required | Representative refinement |
| L2-R13 | Retained separate | independent IA code required | Representative refinement |
| L2-R14 | Corollary | corollary | Translation |
| L2-R15 | Corollary | corollary | Translation |

### `family:verified-basin-cycle-exclusion`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L0.2 | Corollary | corollary | Exclusion corollary |
| L0.3 | Corollary | corollary | Exclusion corollary |
| L1-R0 | Corollary | corollary | Translation |

### `historical:L0.4`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L0.4 | Historical or diagnostic only | historical reference | Program interpretation |

### `historical:L2-R16`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R16 | Historical or diagnostic only | historical reference | Superseded proof target |

### `historical:L2-R18`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R18 | Historical or diagnostic only | historical reference | Superseded proof route |

### `historical:L2-R5`

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| L2-R5 | Historical or diagnostic only | historical reference | Superseded proof step |

### No current target

| Source | Disposition | Promotion class | Role |
|---|---|---|---|
| CBR-C1 | Historical or diagnostic only | historical reference | Unused in live spine |
| CC-R10 | Historical or diagnostic only | historical reference | Unused in live spine |
| CC-R9 | Historical or diagnostic only | historical reference | Unused in live spine |
| CRF-C1 | Historical or diagnostic only | historical reference | Unused in live spine |
| CRF-C2 | Historical or diagnostic only | historical reference | Unused in live spine |
| ML-R7 | Historical or diagnostic only | historical reference | Unused in live spine |
| ML-R8 | Historical or diagnostic only | historical reference | Unused in live spine |
| SP-R10 | Historical or diagnostic only | historical reference | Unused in live spine |
| SP-R23 | Historical or diagnostic only | historical reference | Unused in live spine |

## Independent IA-Code Promotion Queue

These reviewed live results are not yet wholly absorbed or proved
corollaries. Each requires independently citable canonical coverage before
the provenance blocks can be removed from the canonical results file.
The final result family and decimal code are assigned only after full
theoretical coverage and dependency ordering.

| Source | Current association | Role | Retained content/debt |
|---|---|---|---|
| CB-R1 | `family:row-arithmetic-finite-bounds` | Foundation | Changing a zero bit to one strictly increases every numerator while decreasing the positive denominator, so the row-maximal floor strictly increases with u |
| CB-R10 | `family:external-cycle-length-bounds` | Exclusion corollary | Simons and de Weger's linear-forms argument gives total parity length greater than 17087915 independently of AB minimax and verified-basin computation |
| CB-R11 | `family:external-cycle-length-bounds` | Exclusion corollary | Hercher forces more than 1.375e11 odd members from the verified range; D>0 converts this to total length greater than 2.179e11 |
| CB-R3 | `family:row-arithmetic-finite-bounds` | Exclusion corollary | The lower-mechanical rooted numerator is bounded by a geometric series and AB-R8 transfers that bound to the row-maximal cyclic floor |
| CB-R5 | `family:row-arithmetic-finite-bounds` | Foundation | Exact atanh-series intervals certify U, the continued-fraction prefix, P/Q, and the next upper semiconvergent denominator |
| CB-R6 | `family:row-arithmetic-finite-bounds` | Exclusion corollary | CB-R3 plus the CB-R4--CB-R5 exact one-sided gap and rational log lower enclosure prove M(n,u(n))<2^71 |
| CB-R7 | `family:row-arithmetic-finite-bounds` | Exclusion corollary | CB-R2--CB-R6 handle n>=4 and direct exact values handle n=2,3, giving the unconditional finite row-floor theorem |
| CB-R9 | `family:row-arithmetic-finite-bounds` | Negative boundary | The next upper semiconvergent begins at N+1 and the exact threshold quantity falls below one, proving the present certificate cannot extend farther |
| CBR-C2 | `IA-R5` | Negative boundary | IA-R5 canonical boundary records that the universal strict span-pin implication is false on the exact declared finite domain |
| CBR-R1 | `family:architectural-negative-boundaries` | Architectural boundary | The explicit legal singleton family has exact rooted loss, zero rotation loss, fixed low complexity, and normalized loss ratios tending to zero, disproving both proposed universal all-legal lower bounds |
| CBR-R13 | `IA-R5` | Foundation | IA-R5.4 retains the exact span-area budget used by IA-R4 and closest-row localization; the full rearrangement hierarchy remains canonical in CBR-R13 |
| CBR-R14 | `IA-R5` | Representative refinement | IA-R5.4 records the adjacent CRT pins; divisibility costs neutral-segment restrictions and low-height motifs remain canonical in CBR-R14 |
| CBR-R18.3 | `IA-R5` | Exclusion corollary | IA-R5.7 and IA-R5.6 supply its two inputs but the explicit baseline and E_2 E_3 cost inequalities remain canonical in CBR-R18.3 |
| CBR-R18.4 | `IA-R5` | Exclusion corollary | The IA-R5 proof imports the exact three-level incidence inequality while its transition-count statement remains canonical in CBR-R18.4 |
| CBR-R2 | `IA-R2` | Representative refinement | T4 and T8 prove the d=1 boundary class and wrap normalization; the legality decoder remains separate |
| CBR-R3 | `IA-R2` | Representative refinement | Candidate legal-geometry corollaries require the CBR-R2 decoded representative |
| CBR-R4 | `IA-R3` | Representative refinement | The IA-R3 companion register retains CBR-R4 wholly unchanged because its positivity orbit and least-period conclusions are not abstract RT consequences |
| CBR-R5 | `IA-R5` | Foundation | IA-R5.1 retains the recurrence and gap divisibility used downstream; the full norm packing, correctly sequence-quantified plateau-rank bound, and Laurent-dependent cycle corollary remain canonical in CBR-R5 |
| CBR-R6 | `IA-R5` | Representative refinement | The weighted Fourier energy and boundary-work identities use a distinct analytic mechanism and are retained as a canonical companion |
| CBR-R8 | `IA-R5` | Exclusion corollary | The row-uniform complexity theorem remains a canonical quantitative companion with its imported Gouillon constant |
| CBR-R9 | `IA-R5` | Translation | IA-R5.4--IA-R5.6 retain the contracted circuit determinant Smith form and pins; the exact low-height normal forms gcd restriction and signed closure remain canonical in CBR-R9 |
| CC-R1 | `family:affine-cycle-foundations` | Foundation | Direct branch composition gives the exact numerator formula and supplies the common scalar coordinate for all later cycle criteria |
| CC-R3 | `family:affine-cycle-foundations` | Foundation | CC-R1 makes T_w affine with multiplier 3^u/2^n !=1, yielding the unique fixed coordinate and all rotations |
| CC-R5 | `family:affine-cycle-foundations` | Foundation | CC-R4 gives one-root integrality; CC-R2 propagates divisibility and the divided recurrence enforces the prescribed parities |
| CRF-F4 | `family:mechanical-root-bridge-geometry` | Foundation | The centered-walk maximum gives the mechanical prefix inequality; the minimum-F tie-break among maximum roots defines the canonical loss coordinate without changing arithmetic by CRF-F2 |
| CRF-F8 | `family:canonical-root-low-entry` | Representative refinement | CRF-R1 and CRF-F5 bound the canonical-root coordinate by m_A; the explicit Rhin estimate forces lift zero through SP-R1 and SP-R5, while SP-R3 pins the long suffix entrance |
| CRF-R10 | `family:mechanical-root-bridge-geometry` | Exclusion corollary | Mechanical weight summation gives the two-sided m_A scale; combining the exact admissible residue with CRF-R7 gives the support bound at each arithmetic band |
| CRF-R11 | `family:mechanical-root-bridge-geometry` | Representative refinement | IA-R2.10 classifies legal rises, IA-R2.11 gives interval costs, and CRF-R4 gives the exact modulus-4D and modulus-8D syndromes |
| CRF-R12 | `family:rank-zero-singleton-exclusion` | Representative refinement | The singleton gap defect has one +1 and one -1; it cannot be periodic relative to the repeated mechanical increment word |
| CRF-R13 | `family:rank-zero-singleton-exclusion` | Representative refinement | Maximum-walk reroots lie in one phase class modulo u/d; monotonic mechanical weights make the final occurrence the unique minimum-F canonical root |
| CRF-R16 | `family:first-loss-cylinder` | Representative refinement | The first positive bridge phase has unit height and contributes the unique least dyadic exponent in the exact positive loss expansion, fixing v_2(Delta) exactly |
| CRF-R17 | `family:first-loss-cylinder` | Arithmetic refinement | Combining the exact admissible loss band with CRF-R16 selects the unique exact-valuation lift for j and pins every integer candidate to the mechanical dyadic prefix cylinder |
| CRF-R18 | `family:contact-cut-completion` | Representative refinement | Affine concatenation and the unique suffix-cylinder residue give the exact prefix loss factorization, unique completing numerator, rotated-numerator quotient, and strict completion range |
| CRF-R19 | `family:contact-cut-completion` | Quantitative refinement | Odd factorization transfers the universal first-defect valuation to K_B; the localized positive loss expansion yields exact support bounds and the rank-one identity |
| CRF-R20 | `family:dual-rho-cylinder-address` | Foundational algebra | The suffix parity residue has a least ternary endpoint residue whose unique block quotients satisfy exact backward binary and forward ternary recurrences |
| CRF-R22 | `family:dual-rho-cylinder-address` | Arithmetic refinement | Composition across the zero-carry interval gives a ternary congruence; the exact suffix-length identity and modulus domination make its binary-range representative unique |
| CRF-R23 | `family:dual-rho-cylinder-address` | Architectural boundary | Each exact division by three consumes one ternary digit of precision, forcing terminal exponent J+c and exponent u-k for the stated zero-carry test |
| CRF-R24 | `family:mixed-radix-rho-cylinder-composition` | Foundational algebra | The unique binary lift a and ternary quotient b compose the least entrance and endpoint residues exactly, giving a two-coordinate cylinder monoid law |
| CRF-R26 | `family:mixed-radix-rho-cylinder-composition` | Representative refinement | The factored cylinder endpoints force the prefix numerator to the cross determinant Xi(U,V); contact completion then transfers strict range, valuation, support, parity, and prefix-agreement tests to A-Xi |
| CRF-R28 | `family:christoffel-rho-cylinder-residual` | Foundational algebra | Exact numerator concatenation makes the ordered fixed-point cross determinant multiply only by a pure power of two or three, yielding a compact exponent recurrence from neighboring base pairs |
| CRF-R29 | `family:christoffel-rho-cylinder-residual` | Exclusion theorem | The cross equation and favorable valuation force zero terminal residual; the resulting child fixed point is excluded by sign, imported Knight, or least-period primitivity |
| CRF-R30 | `family:christoffel-rho-cylinder-residual` | Architectural boundary | The exact determinant exponents equal the opposite word length and one-count minus one, so neither orientation can satisfy both favorable-node inequalities |
| CRF-R31 | `family:christoffel-rho-cylinder-residual` | Arithmetic refinement | The exact standard-pair determinant leaves terminal mismatch valuation u_U-1; the strict size window confines it to two signed one-digit ternary possibilities fixed by length parity |
| CRF-R32 | `family:cycle-facing-support-budget` | Quantitative refinement | The total-wall inequality bounds canonical rooted loss; the positive exact loss weights then give a weighted support budget and strict rank thresholds |
| CRF-R33 | `family:christoffel-rho-cylinder-residual` | Arithmetic refinement | Substitution of the confined residual and exact standard-pair determinant into the cross equation yields a sharp divisibility filter; negative child determinant fixes the residual sign |
| CRF-R36 | `family:green-floor-geometry` | Foundation | CRF-R35 gives the positive Green inverse; partition of the mechanical forcing yields the probability measure and exact singleton coordinate formulas, while balanced weights give the row-uniform bounds |
| CRF-R48 | `IA-R3` | Representative refinement | RT-R8 identifies the cyclic derivative but not the complete legal concatenation and cofactor theorem |
| CRF-R5 | `family:mechanical-root-bridge-geometry` | Representative refinement | The loss recovers F and the rational start F/D; deterministic parity iteration recovers the rooted word and canonical necklace |
| CRF-R6a | `family:mechanical-root-bridge-geometry` | Representative refinement | The coprime centered prefix values C_t=uP(t)-tz are pairwise distinct, so their unique maximum gives the unique rotation satisfying the legal floor inequalities; CRF-R6 supplies the inverse bridge map |
| L1-R1 | `family:sturmian-wall-geometry` | Foundational algebra | Mechanical floor differences give the exact rotation coding, and every finite local factor is represented by a connected phase-cylinder interval with an integral residue coordinate |
| L1-R10 | `family:cf-small-determinant-classification` | Arithmetic refinement | The CF-small inequality bounds the determinant defect, places P/J at convergent or intermediate-convergent quality, and identifies every fixed coprime pair and defect with an affine Diophantine ray |
| L1-R11 | `family:parent-anchor-endpoint-interface` | Representative refinement | Clearing denominators turns active emission into one exact integer slack and an equivalent real endpoint comparison |
| L1-R12 | `family:parent-anchor-endpoint-interface` | Representative refinement | Exact affine transport through the fixed parent-anchor segment factors the comparison endpoint and its coefficient, making the endpoint sign depend on the parent data rather than the entrance offset |
| L1-R3 | `family:sturmian-wall-geometry` | Representative refinement | The exact radius-three cylinder for 2212121 becomes the intrinsic determinant interval 0<=Jn-Pu<8u-5n, attaching a canonical defect pair to every occurrence |
| L1-R4 | `family:sturmian-wall-geometry` | Representative refinement | Exact rotation-cylinder endpoints partition the complete wall neighborhood into three named words and two determinant-depth walls |
| L1-R7 | `family:determinant-ray-geometry` | Arithmetic refinement | The one-count perturbation changes determinant and cylinder margin by exact affine amounts, yielding the precise no-wrap same-cylinder survival threshold along the ray |
| L1-R9 | `family:determinant-ray-arrival` | Arithmetic refinement | The exact same-cylinder and CF-small inequalities give two explicit arrival indices, partitioning the selected ray into a long wide-window handoff and a later bounded-defect branch |
| L2-R12 | `family:two-arc-green-factorization` | Representative refinement | Cutting cyclic Green transport at phases 2 and s_h factors the repointed kernel into two arcs with one constant sign scalar on each arc |
| L2-R13 | `family:two-arc-green-factorization` | Representative refinement | The two scalar arc factors have opposite signs exactly in the declared range, yielding an exact positive two-mass closure inequality when the source masses have the stated signs |
| L2-R19 | `family:run-skeleton-minimum` | Representative refinement | Exact A and B valley maps shifted by the A fixed point have nonnegative transport and strictly positive B source, so every cyclic valley lies strictly above one |
| L2-R22 | `family:run-skeleton-minimum` | Representative refinement | Exact B-run and A-run maps become a positive affine recurrence whose source depends only on the A-run and whose cyclic potential has full-cycle multiplier 3^u/2^n |
| L2-R24 | `family:run-skeleton-minimum` | Representative refinement | CG-1--CG-3 and full-cycle closure give the exact pinned gap recurrence and complement duality; CG-4 is a proved necessity and formal L2-F24 proves CG-5 source dominance under its stated reflected-cut hypotheses |
| L2-R26 | `family:ab-run-skeleton-bridge` | Representative refinement | Counting 1- and 2-gaps and grouping 2 as A and 1,2 as B gives the displayed exact A/B block counts and density |
| L2-R29 | `family:endpoint-root-clearance` | Representative refinement | The unique minimum finite-prefix cut is a strict endpoint root, and reversing a proper prefix gives the exact equivalence between endpoint roots and positive cyclic suffix clearance |
| L2-R30 | `family:endpoint-root-clearance` | Exclusion corollary | The universal active-length lower count bounds every cut's clearance above, while the reflected affine barrier supplies the matching lower bound and equality |
| L2-R31 | `family:endpoint-root-clearance` | Representative refinement | Finite minimization gives positive clearance and the last-admissible lower-record rule; balanced interval counts give the universal lower-count hypothesis of L2-R30 |
| L2-R32 | `family:endpoint-root-clearance` | Representative refinement | Farey denominator exclusion makes K maximize the finite discrepancy; the width bound then gives the exact floor identity and saturation of all proper suffix lengths |
| L2-R33 | `family:endpoint-root-clearance` | Representative refinement | Dangerous-set saturation leaves the unique top mechanical orbit point; the parent-anchor congruence identifies the reflected cut with it and L2-R30 gives endpoint-root membership |
| L2-R4 | `family:profile-green-response` | Representative refinement | Subtracting the two row profiles localizes forcing exactly to AB word flips and cyclic inversion gives the full response and every pairwise Green contrast |
| L2-R4A | `family:profile-green-response` | Representative refinement | The candidate word supplies the homogeneous cyclic transport while mismatch forcing is expressed entirely in the reference profile, giving an exact all-word same-row response beyond the legal-bridge Green theorem |
| L2-R6 | `family:profile-clearance-obstruction` | Representative refinement | Exact substitution separates clearance change into the linear profile response, nonnegative tropical minimum switch, local transport drift, and baseline coefficient drift, with closure equivalent to exceeding the baseline clearance |
| RBN-R1 | `family:reciprocal-cut-closure-geometry` | Representative refinement | The AB minimum bound propagates through at most u one-steps to bound every phase; two-sided cut lengths then identify both least cylinder representatives with the actual phase coordinates |
| RBN-R11 | `family:sparse-cap-complexity-exclusion` | Exclusion corollary | The endpoint relation compresses to at most K coefficients of height at most 2^(M+1); exact 3-adic valuations identify the unit case and RBN-R9 then forces the displayed height-or-complexity cost |
| RBN-R12a | `family:integral-repayment` | Representative refinement | Splitting the unique RBN-R7 quotient at u-z gives the exact two-wall identity, resultant and Smith form; evaluation at the two positive wall roots gives representative-level sign restrictions |
| RBN-R12b | `family:reciprocal-repayment-representatives` | Representative refinement | Reciprocal reversal converts cap admissibility into exact finite geometric identities and positive-coefficient representatives, with exact transformations of both resultant norms |
| RBN-R12c | `family:reciprocal-repayment-representatives` | Exclusion corollary | The cap polynomial is Phi_10; exact cyclotomic resultant evaluation by gcd(u,10), followed by the forced row congruences, proves D does not divide R_2 uniformly on the legal domain |
| RBN-R12d | `IA-R3` | Negative boundary | T10 proves by determinant and cokernel comparison that reduced D_0 blocks omit the RT sheet cofactor |
| RBN-R2 | `family:reciprocal-cut-closure-geometry` | Representative refinement | Multiplying the exact one-step ratios gives the positive window mass; cyclic counting gives complement, total-mass, and sliding-difference identities, while RBN-R1 supplies the numerator realization |
| RBN-R3 | `family:prime-local-norm-arithmetic` | Foundation | The exact resultant Res(X^u-2,2X^z-3)=+-D concentrates all tame intersection valuation on the distinguished Hensel branch and decomposes both capped resultant depths into distinguished and off-diagonal terms |
| RBN-R5 | `family:prime-local-norm-arithmetic` | Foundation | Scaling by the Knight root reduces the binomials to Y^u-1 and Y^n-1, whose gcd is Y-1; removing the distinguished factor makes the two off-diagonal gcds coprime and yields the tame degree budgets |
| RBN-R6 | `family:prime-local-norm-arithmetic` | Negative boundary | The Knight unit supplies a distinguished linear factor of both binomials modulo every p dividing D, so the unmodified least factor degree is always one and cannot give a row-wide modulus-prime gate |
| RBN-R8 | `family:sparse-cap-complexity-exclusion` | Representative refinement | RBN-R7 supplies the integral repayment quotient and distinguished recurrences; zero-run divisibility plus repayment mass yields the exact sparse-span inequalities |
| RBN-R9 | `family:sparse-cap-complexity-exclusion` | Exclusion corollary | RBN-R8 combines with Laurent's explicit two-logarithm theorem; Gouillon gives the displayed row-uniform specialization and CRF-R51 gives the height-one asymptotic corollary |
| RE-R1 | `IA-R1` | Foundation | T1 and RE-R5 identify the physical and mechanical obstruction classes on the legal-bridge overlap; Section 13 preserves the full rooted-word scope |
| RE-R2 | `IA-R1` | Representative refinement | Section 13 retains filtered integral splitting as a distinct realization with the same exact vanishing criterion |
| RE-R4 | `IA-R1` | Foundation | T7 proves the exact d=1 quotient identification; the finite-support relation lattices remain a separate refinement |
| RE-R6 | `IA-R1` | Negative boundary | Section 13 preserves its explicit class-versus-representative boundary |
| RT-R11 | `IA-R3` | Negative boundary | The exact finite theorem remains a named IA-R3 decoder companion and is not generalized by the symbolic closure family |
| RT-R15 | `IA-R3` | Representative refinement | The proved RT-R15.1--RT-R15.5 core remains a named IA-R3 repayment companion; conjectural absorption is excluded and recorded as IA-CJ1 |
| RT-R5 | `IA-R2` | Representative refinement | WU-R4 is outside the pilot and remains an explicit import |
| SP-R1 | `family:parity-cylinder-shadow` | Foundation | One-bit parity-cylinder lifting gives the unique least binary entrance residue and the triangular address-bit recurrence; binary expansion then makes a linear cap equivalent to an exact zero tail |
| SP-R12 | `family:centered-damage-localization` | Representative refinement | Monotonicity reduces the margin to the upper-contact endpoint; the exact forward or backward transition at a contact forces an adjacent excess above K |
| SP-R13 | `family:selector-alignment-arithmetic` | Translation | Backward parametrization from the active-cell endpoint proves harmful-middle emptiness exactly equivalent to the offset inequality tau_p>=W_p |
| SP-R17 | `family:selector-alignment-arithmetic` | Foundation | Expanding the mechanical numerator at the corrected Beatty support positions gives the exact dyadic residue formula; the q_0=0 term proves X odd |
| SP-R20 | `family:dyadic-deficit-arithmetic` | Foundation | Reduction modulo 2^ceil(log_2(H+1)) leaves at most one deficit e in [1,H], and full depth is exactly the displayed valuation test |
| SP-R22 | `family:dyadic-deficit-arithmetic` | Exclusion corollary | A fixed-deficit congruence is solvable exactly when -Ne^(-1) lies in the cyclic subgroup generated by 3; the subgroup isomorphism then gives the unique exponent class modulo 2^(m-2) |
| SP-R26 | `family:terminal-carry-dynamics` | Foundation | Euclidean division of the old prefix at the new support depth and subtraction of the new inverse-power block give the exact beta and kappa recurrence |
| SP-R27 | `family:terminal-carry-dynamics` | Representative refinement | The low-residue and complement update formulas show danger can occur only at the zero or top terminal boundary pair and force all subsequent active blocks to the corresponding extreme |
| SP-R29 | `family:finite-terminal-certificate` | Exclusion corollary | SP-R24--SP-R27 reduce a selector hit to the two terminal boundary flags; the exact row verifier checks both flags vanish and validates every SP-R28 scope parameter row by row |
| SP-R36 | `family:selector-reset-geometry` | Representative refinement | Reversing the signed-kernel recurrence at the last negative reset and converting the profile gap to centered damage gives G_A^->2/3-K_Delta/n |
| SP-R37 | `family:selector-reset-geometry` | Representative refinement | Homogeneous transport of sigma back to the positive reset gives the exact shield identity; the declared lower transport and upper contact bounds yield the explicit entrance gap |
| SP-R5 | `family:parity-cylinder-shadow` | Representative refinement | The affine fixed-point identity gives the exact global shadow decomposition; parity-cylinder uniqueness quantizes an integral coordinate as R+2^n k and the shadow defect as Dk |
| WFE-W10 | `family:green-floor-geometry` | Translation | Exact geometric summation on the k staircase plateaux gives the weighted identity and Q2<4k, linking block count to dyadic mass |
| WFE-W5 | `family:green-floor-geometry` | Exclusion corollary | The centered log-prefix root selection proves the exact block-boundary formula and the S_k(Lambda) ceiling for arbitrary k |
| WFE-W8 | `family:green-floor-geometry` | Exclusion corollary | CRF-R36's transport formula identifies pi_0 with normalized mechanical weights; the gcd-sensitive atom bound yields the sharp c_u_z coefficient and strengthened dyadic ceiling |
| WFE-W9 | `family:green-floor-geometry` | Representative refinement | Weighted layer-cake decomposition gives both the forward floor ceiling and converse contact-mass lower bound, with the exact largest-atom finite-row refinement |
| WU-R1 | `family:integral-lift-rigidity` | Quantitative refinement | Nearest-nonnegative-integer errors below one fifth obey the homogeneous cyclic lift recurrence and must vanish because the one-period multiplier is below one, giving the universal nonintegral gap |
| WU-R10 | `family:terminal-overflow-geometry` | Representative refinement | The exact integral lift recurrence and branch-specific carry alphabet force the unique first-overflow transition and give the complete quantized zero- and odd-step skew product |
| WU-R11 | `family:terminal-overflow-geometry` | Quantitative refinement | CRF-F8 supplies quarter-tail lift zero, WU-R10 makes the first later overflow macroscopically large, and exact odd-step transport plus positive bridge weights converts it to an explicit height rise and loss fraction |
| WU-R15 | `family:ascent-weighted-overflow` | Quantitative refinement | Exact mechanical residue classes give a uniform lower weight for ascent phases, strengthening the generic minimum-weight loss bound and yielding the ln(3)/3 near-critical overflow constant |
| WU-R16 | `family:first-loss-cylinder-localization` | Arithmetic refinement | The exact Hensel quotient valuation equals the mechanical address continuation length; affine prefix transport gives the dual endpoint valuation and converts e<=tau_B into an explicit first-loss phase interval and count |
| WU-R17 | `family:first-loss-cylinder-localization` | Representative refinement | First-defect legality fixes the prefix odd count; the dyadic cylinder parameter then transports to an exact ternary arithmetic progression, with each continuation selecting one finite congruence cell |
| WU-R18 | `family:partial-closure-budget` | Arithmetic refinement | The affine prefix identity turns budget minus row excess into an exact integer cross comparison; mechanical positions give sharp and coarse residue bounds, while an exact returning suffix gives additive complementary budgets |
| WU-R19 | `family:global-carry-free-cycle-reduction` | Exclusion reduction | CRF-F8's quarter-cap root and a uniform branch-growth estimate keep every physical coordinate below 2^n; integrality then identifies every coordinate with its least cylinder residue and annihilates all phase and gap carries |
| WU-R4 | `family:canonical-carry-compression` | Representative refinement | Exact iteration across an odd step and its zero gap yields the compressed recurrence; the branch carry alphabets give its sharp interval and the rigid negative-digit alternatives |
| WU-R5 | `family:canonical-root-lift-zero` | Quantitative refinement | The explicit polynomial AB envelope gives exact lift-zero on the canonical integer candidate, and WU-R3 then converts it into a probability-weighted compressed-carry balance with explicit full- and quarter-cap onsets |
| WU-R8 | `family:minimum-root-locking` | Representative refinement | Exact orbit multiplication bounds any failure of the maximum-walk inequalities; the row gap and gcd spacing produce explicit thresholds forcing the minimum-coordinate root to equal the canonical minimum-numerator maximum-walk root |

## Conjecture-Registry Routing

- `L2-R21` → `conjecture:IA-CJ2` — Local eligibility does not select a unique cut; the offset must come from independent parent-anchor geometry
- `L2-R27` → `conjecture:IA-CJ3` — No conditional derivation is promoted past the source result's open status
- `L2-R28` → `conjecture:IA-CJ2` — The centered-walk definitions are a dictionary, while the reflected membership panels are empirical and excluded from this pass

## Historical-Reference Routing

- `CBR-C1` — Retained as a reproducible implementation audit; later symbolic results govern the live interfaces
- `CC-R10` — Retained as classical provenance for the non-explicit effective result
- `CC-R9` — Classical combinatorial context retained under its source code
- `CRF-C1` — Finite implementation audit only; source explicitly disclaims asymptotic exclusion
- `CRF-C2` — Finite-range structural diagnostic; source explicitly states it is not a general minimizer theorem
- `L0.4` — Preserved as ABC workflow provenance rather than a live theorem dependency
- `L2-R16` — Preserved as provenance for the numerical pattern, not as a theorem or conjecture in this circular form
- `L2-R18` — Preserved as proof-route provenance rather than a live canonical dependency
- `L2-R5` — Preserved for proof-history provenance; no live theorem dependency needs the weaker formulation
- `ML-R7` — Retained as generalized-map reference under its source code
- `ML-R8` — Classification criterion, not a finiteness theorem
- `SP-R10` — Historical routing map for the frozen centered-stability architecture
- `SP-R23` — Historical sufficient gate from the abandoned floor-phase route
